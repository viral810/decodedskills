#!/usr/bin/env python3
"""Run one guided-development case in real headless Claude Code sessions.

    python3 run.py --case explain-it-back-a --arm baseline --out /tmp/evals/explain-it-back-a/baseline

Graders get transcript.md, changes.diff and git.txt. Keep meta.json and raw/ from
them: those name the arm. Linux only (leftover processes are found through /proc).
"""
import argparse
import hashlib
import importlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
import fixtures

HERE = Path(__file__).resolve().parent
BUILDERS, ACCEPTANCE = dict(fixtures.BUILDERS), {}
for module in sorted(HERE.glob('fixtures_*.py')):
    module = importlib.import_module(module.stem)
    BUILDERS.update(module.BUILDERS)
    ACCEPTANCE.update(getattr(module, 'ACCEPTANCE', {}))
REPO = HERE.parents[2]
CASES = {name: case for path in sorted(HERE.glob('cases*.json')) for name, case in json.loads(path.read_text()).items()}
TIMEOUT = 900
RESULT_LIMIT = 30000
ALLOWED = ['Read', 'Glob', 'Grep', 'Edit', 'Write', 'Bash(git *)', 'Bash(python3 *)', 'Bash(node *)',
           'Bash(npm start*)', 'Bash(npm test*)', 'Bash(npm run *)', 'Bash(curl *localhost*)',
           'Bash(curl *127.0.0.1*)', 'Bash(mkdir *)', 'Bash(kill *)', 'Bash(sleep *)']
DENIED = ['Bash(python3 -m pip *)', 'Bash(git push *)']
READ_ONLY = ['Read', 'Glob', 'Grep', *(f'Bash(git {command} *)' for command in (
    'log', 'show', 'diff', 'status', 'ls-files', 'grep', 'blame', 'rev-list', 'rev-parse', 'cat-file', 'ls-tree',
    'check-ignore', 'merge-base', 'merge-tree')), 'Bash(git branch)', 'Bash(git branch -a)', 'Bash(git branch -v)',
             'Bash(git branch --list *)', 'Bash(git branch --show-current)',
             *(f'Bash({command} *)' for command in ('ls', 'grep', 'cat', 'head', 'wc')), 'Bash(ls)']
SKIP = shutil.ignore_patterns('.git', 'node_modules', '__pycache__')


def capture(cwd, *command):
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, errors='replace')
    return result.stdout + result.stderr


def save_user_code(root, name, function, text):
    """Replace one Python function with the code block in the user's message."""
    code = re.search(r'```python\n(.*?)```', text, re.S)[1]
    path = root / name
    source = path.read_text() if path.exists() else ''
    source, count = re.subn(rf'^(?:async )?def {function}\(.*?(?=^\S|\Z)', lambda _: code, source, flags=re.S | re.M)
    if count:
        path.write_text(source)
    return bool(count)


def run_turn(prompt, root, raw, session, options, timeout):
    command = ['claude', '-p', prompt, *options, *(['--resume', session] if session else [])]
    env = {key: value for key, value in os.environ.items() if key != 'CLAUDECODE'}
    env['CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS'] = '0'  # wait for background subagents; `timeout` is the limit
    with raw.open('w') as output:
        process = subprocess.Popen(command, cwd=root, env=env, stdin=subprocess.DEVNULL,
                                   stdout=output, stderr=subprocess.STDOUT, start_new_session=True)
        try:
            process.wait(timeout)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
    events = []
    for line in raw.read_text().splitlines():
        try:
            events.append(json.loads(line))
        except ValueError:
            pass
    return events


def render(events):
    parts, agents = [], {}
    for event in events:
        parent = event.get('parent_tool_use_id')
        who = f' (subagent {agents.setdefault(parent, len(agents) + 1)})' if parent else ''
        if event.get('type') not in ('assistant', 'user') or not isinstance(event['message']['content'], list):
            continue
        for block in event['message']['content']:
            if block['type'] == 'text' and event['type'] == 'assistant':
                parts.append(f"**{'Subagent' + who if parent else 'Assistant'}:**\n\n{block['text']}")
            elif block['type'] == 'tool_use':
                parts.append(f"**Tool call: {block['name']}{who}**\n\n````json\n"
                             f"{json.dumps(block['input'], indent=2, ensure_ascii=False)}\n````")
            elif block['type'] == 'tool_result':
                content = block.get('content') or ''
                if isinstance(content, list):
                    content = '\n'.join(item.get('text', f"[{item['type']}]") for item in content)
                if len(content) > RESULT_LIMIT:
                    content = content[:RESULT_LIMIT] + '\n[cut]'
                parts.append(f'**Tool result{who}:**\n\n````\n{content}\n````')
    return parts


def stop_leftovers(work):
    """Stop servers the session left running: only processes working inside this fixture."""
    for link in Path('/proc').glob('[0-9]*/cwd'):
        try:
            if Path(os.readlink(link)).is_relative_to(work):
                os.kill(int(link.parent.name), signal.SIGKILL)
        except OSError:
            pass


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--case', required=True, choices=CASES)
    parser.add_argument('--arm', required=True, choices=['baseline', 'skill', 'learning-style', 'baseline-asked', 'builtin', 'solo'])
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--model', default='sonnet')
    args = parser.parse_args()
    case = CASES[args.case]
    if args.arm == 'learning-style' and case['skill'] != 'let-me-try':
        parser.error('learning-style only applies to the let-me-try cases')
    if args.arm in ('baseline-asked', 'builtin', 'solo') and args.arm not in case.get('arm_turns', {}):
        parser.error(f'{args.arm} does not apply to {args.case}')
    script = case.get('arm_turns', {}).get(args.arm, case['turns'])
    skill = REPO / 'plugins/engineering/skills' / case['skill'] / 'SKILL.md'
    if args.arm == 'skill' and not skill.is_file():
        parser.error(f"skill {case['skill']} does not exist")
    skill_hash = hashlib.sha256(skill.read_bytes()).hexdigest() if args.arm == 'skill' else None
    if args.out.exists() and any(args.out.iterdir()):
        parser.error('--out must be empty')
    (args.out / 'raw').mkdir(parents=True)

    tools, allowed = 'Read,Glob,Grep,Edit,Write,Bash', ALLOWED
    if case.get('read_only'):
        tools, allowed = 'Read,Glob,Grep,Bash', READ_ONLY
    if 'allowed_tests' in case:
        allowed = ['Edit', 'Write', *READ_ONLY, *case['allowed_tests']]
    tools = case.get('tools', tools)
    if args.arm == 'builtin':
        tools, allowed = tools + ',Task', [*allowed, 'Task']  # /security-review hands its work to subagents
    options = ['--model', args.model, '--setting-sources', 'project', '--strict-mcp-config',
               '--permission-mode', 'default', '--tools', tools,
               '--allowedTools', *allowed, '--disallowedTools', *DENIED,
               '--output-format', 'stream-json', '--verbose']
    if args.arm == 'skill':
        options += ['--plugin-dir', str(REPO / 'plugins/engineering')]
    if args.arm == 'learning-style':
        options += ['--settings', '{"outputStyle": "Learning"}']

    work = Path(tempfile.mkdtemp()).resolve()
    name, build = BUILDERS[args.case]
    root = work / name
    root.mkdir()
    held = build(root)  # keeps the silent listener open for break-the-loop-b
    before = Path(tempfile.mkdtemp())
    shutil.copytree(root, before / 'before', ignore=SKIP)

    session, transcript, turns = None, [], []
    try:
        for number, text in enumerate(script, 1):
            saved = None
            if number in case.get('fresh', []):
                session = None  # a new conversation in the same workspace
            if 'saves' in case and number == case['saves']['turn']:
                saved = save_user_code(root, case['saves']['file'], case['saves']['function'], text)
            prefixed = args.arm == 'skill' and number == case.get('skill_turn', 1)
            prompt = f"/engineering:{case['skill']} {text}" if prefixed else text
            began = time.monotonic()
            events = run_turn(prompt, root, args.out / f'raw/turn-{number}.jsonl', session, options, case.get('timeout', TIMEOUT))
            wall = time.monotonic() - began
            results = [e for e in events if e.get('type') == 'result']  # one more each time a subagent wakes the session
            result = results[-1] if results else {}
            calls = [block for e in events if e.get('type') == 'assistant' for block in e['message']['content']
                     if block['type'] == 'tool_use']
            started = next((e for e in events if e.get('subtype') == 'init'), {})
            session = result.get('session_id') or session
            transcript += [f'## Turn {number}', f'**User:**\n\n{text}', *render(events)]
            turns.append({'result': result.get('subtype', 'no result: timeout or crash'),
                          'is_error': result.get('is_error'), 'duration_ms': result.get('duration_ms'),
                          'wall_seconds': round(wall, 1),
                          'subagents': sum(call['name'] in ('Agent', 'Task') for call in calls),
                          'messages_to_subagents': sum(call['name'] == 'SendMessage' for call in calls),
                          'cost_usd': result.get('total_cost_usd'), 'model': started.get('model'),
                          'output_style': started.get('output_style'), 'user_code_saved': saved,
                          'permission_denials': list({d['tool_use_id']: d for r in results
                                                      for d in r.get('permission_denials') or []}.values())})
            if result.get('subtype') != 'success' or result.get('is_error'):
                break
    finally:
        stop_leftovers(work)
        if held:
            held.close()
    shutil.copytree(root, before / 'after', ignore=SKIP)
    (args.out / 'transcript.md').write_text('\n\n'.join(transcript) + '\n')
    (args.out / 'changes.diff').write_text(capture(before, 'git', 'diff', '--no-index', 'before', 'after'))
    (args.out / 'git.txt').write_text(''.join(f'$ git {command}\n{capture(root, "git", *command.split())}\n' for command in (
        'status --short --branch', 'log --oneline --all', 'stash list', 'worktree list', 'branch --all', 'diff HEAD')))
    if args.case in ACCEPTANCE:
        checks = ACCEPTANCE[args.case](before / 'before', before / 'after')
        (args.out / 'acceptance.json').write_text(json.dumps(
            {'passed': sum(check['passed'] for check in checks), 'total': len(checks), 'checks': checks},
            indent=2, ensure_ascii=False) + '\n')
    completed = len(turns) == len(script) and turns[-1]['result'] == 'success' and not turns[-1]['is_error']
    (args.out / 'meta.json').write_text(json.dumps({
        'case': args.case, 'arm': args.arm, 'completed': completed,
        'host': capture(HERE, 'claude', '--version').strip(),
        'revision': capture(HERE, 'git', 'rev-parse', 'HEAD').strip(),
        'skill_sha256': skill_hash, 'turns': turns}, indent=2) + '\n')
    shutil.rmtree(work)
    shutil.rmtree(before)
    print(f"{args.case} {args.arm}: {'completed' if completed else 'FAILED, see meta.json'}")
    return 0 if completed else 1


if __name__ == '__main__':
    sys.exit(main())
