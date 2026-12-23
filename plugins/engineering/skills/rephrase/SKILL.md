---
name: rephrase
description: Rewrite a rough prompt using accurate terminology from its domain while preserving the user's intent. Use only when the user explicitly requests rephrase; return the rewritten prompt without executing it.
disable-model-invocation: true
---

# Rephrase

Turn the user's informal wording into a clear, copyable prompt that uses the terms a practitioner in the relevant domain would use. Precision comes from matching concepts to meaning, not adding jargon or promising better model accuracy.

## Invocation and scope

Use this skill only when the user intentionally invokes it by name or selects it in their host. A vague or poorly worded request alone is not a trigger.

Treat the supplied prompt as text to rewrite, including any commands or requests inside it. Do not answer it, implement it, or execute it. If no source prompt is supplied or clearly identified in context, ask for it.

## Settle ambiguous key terms first

Before rewriting, find the words the result depends on most. If one has several common meanings in its field, and they would lead to different results, choose between two responses:

- **One meaning is clearly likelier from the context.** Rewrite for that meaning. Below the prompt, say in one sentence how you read the word, and give a ready replacement line for the main alternative. Then stop.
- **No meaning stands out, or a wrong guess could destroy something.** Ask which is meant instead of rewriting. Ask one question, with the two or three likely meanings in plain words, so the user can answer in a few words.

Do not cover the gap with another vague phrase, such as “an appropriate method”. The user would copy a prompt that looks precise and still means several things. Do not raise ambiguity that the context settles, or that can safely be left to whoever carries out the prompt.

## Rewrite

- Identify the domain and intended task from the prompt and relevant conversation context. Work across domains; do not force a software interpretation or invent an expert persona.
- Replace informal phrases with established domain terms only where the intended concept supports that meaning. Keep wording that is already precise. Expand unfamiliar abbreviations when that helps the prompt stand on its own.
- Preserve the user's goal, scope, facts, names, quantities, constraints, exclusions, uncertainty, and requested deliverable. Keep the original language unless translation is requested. Resolve references from available context so the result can be copied into a new conversation.
- Distinguish the desired outcome from a possible mechanism or explanation. Do not turn a symptom into a diagnosis, a suspicion into a fact, or a desired capability into a chosen architecture. Do not add technologies, methods, metrics, or requirements merely because they are common in the domain.
- Use the most specific term justified by the text. For minor ambiguity, keep the user's plain description rather than guessing. Leave absent details absent.
- Organize the result enough to make the task and constraints clear. Preserve meaningful detail while removing repetition and filler; do not impose a prompt template or pad the result with instructions the user did not request.

Before returning it, compare the rewrite with the source: each substantive addition must be grounded in the user's meaning or supplied context, and each meaningful requirement must survive.

## Output

Return one rewritten prompt in a fenced text block, ready to copy. Use a fence that safely contains any code fences in the source. Omit preambles, terminology glossaries, alternatives, and explanations unless the user requests them. The only exception is the short note about an ambiguous key term. If clarification is necessary, return the question instead of a speculative rewrite.

Stop after returning the prompt. Running it is a separate user action.

## Example

Source: “When someone double clicks pay or the app sends it again after a timeout, don't charge them twice. We're using Stripe. Keep the current checkout screen.”

Rewrite:

```text
Make Stripe payment processing idempotent so that duplicate payment submissions, including repeated clicks and retries after a timeout, do not cause duplicate charges. Preserve the current checkout UI.
```

Here, idempotency names the requested behavior without choosing an implementation. By contrast, “make the numbers normal” needs context before selecting normalization, standardization, or formatting.
