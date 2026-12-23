# rephrase

Rewrite a rough prompt using accurate terminology from its domain while preserving what you meant. It works across domains, from software and marketing to photography, inventory, audio, and statistics.

You invoke it intentionally. It returns one copyable prompt and stops, so you can review it before using it. When a key word could mean several things, it either tells you how it read the word and gives a replacement line, or asks you which you meant.

## Install

`rephrase` is included in the `engineering` plugin from the `decodedskills` repository marketplace. Follow the [host-specific installation instructions](../../../../README.md#installation). Agents that support individual skill directories can use this directory, including its `agents/openai.yaml` invocation policy.

## Usage

In Codex with the engineering plugin installed, invoke `$engineering:rephrase` followed by your rough prompt:

```text
$engineering:rephrase
We get the same booking request twice sometimes when the phone loses signal and tries again. Make sure it doesn't reserve two rooms. Keep the API the way it is, and don't pick a new database for us.
```

In Claude Code with the engineering plugin loaded, use `/engineering:rephrase` followed by the same prompt. In another compatible host, explicitly select the skill and supply your prompt.

If you install this directory as an individual Codex skill instead of installing the plugin, its name is `$rephrase`. Use one installation route to avoid duplicates.

The response uses domain terms supported by your meaning. It preserves constraints, exclusions, uncertainty, and the original language. It does not add a technology choice, implementation plan, or other requirements. The rewritten request is not executed.

## Examples

These are the actual responses from an eight-case behavioral trial. The seven complete rewrites are shown in copyable blocks; the ambiguous request receives a question. Wording can vary between runs.

### 1. Software reliability

Input: “We get the same booking request twice sometimes when the phone loses signal and tries again. Make sure it doesn't reserve two rooms. Keep the API the way it is, and don't pick a new database for us.”

```text
Make booking requests idempotent so that duplicate submissions caused by retries after a phone loses connectivity do not reserve two rooms. Preserve the existing API and do not select a new database.
```

### 2. Marketing experiments

Input: “Split new visitors randomly, half to the old signup page and half to the new one. I wanna know which gets a bigger percentage to finish signup, not which makes more money. Only new visitors.”

```text
Set up an A/B test that randomly assigns new visitors equally between the existing signup page and the new signup page. Compare signup completion rates to determine which page converts a higher percentage of visitors. Include only new visitors, and measure signup completion rather than revenue.
```

### 3. Photography

Input: “The stuff in my indoor photos looks way too orange from the lamps. Tell me how to get the whites white without making people's faces look blue. Don't recommend buying gear.”

```text
Explain how to correct the warm orange color cast from indoor lighting in my photos using white balance adjustments, so whites appear neutral without making people's skin tones look blue. Do not recommend buying equipment.
```

### 4. Inventory

Input: “We keep running out of these parts before the next shipment. Suppliers take about 3 weeks. Help me figure out when to reorder using how many we actually use, but don't decide the order size yet.”

```text
Help me determine the reorder point for these parts using actual consumption and a supplier lead time of approximately three weeks, so we avoid stockouts before the next shipment arrives. Do not determine the order quantity yet.
```

### 5. Audio

Input: “My mix sounds crunchy just on the loudest snare hits, and I think the meter goes red then. Help me work out what's happening. Leave the vocal volume alone and don't assume I need a compressor.”

```text
Help me diagnose distortion that occurs only on the loudest snare hits in my mix. I suspect the level meter goes into the red on those hits, but I am not certain. Leave the vocal level unchanged and do not assume a compressor is needed.
```

### 6. Statistics

Input: “For my survey data, shift each column so its average is zero and then scale it so its standard deviation is one. Leave the missing entries missing. Don't delete any rows.”

```text
Standardize each column of my survey data to a mean of zero and a standard deviation of one. Preserve missing values and do not delete any rows.
```

### 7. Ambiguity

Input: “Compress this before I send it.”

Response: “What would you like me to compress, and do you mean shorten text or reduce a file’s size?”

### 8. French web content

Input: “Je veux que les titres de ma page soient bien rangés pour qu'on sache ce qui est le titre principal et les sous-parties. Ne change pas les mots, juste leur niveau.”

```text
Organise la hiérarchie des titres de ma page pour distinguer clairement le titre principal et les sous-parties. Ne modifie pas leur texte, uniquement leur niveau de titre.
```

## Invocation policy and validation

Automatic invocation is disabled with `policy.allow_implicit_invocation: false` for Codex and `disable-model-invocation: true` for hosts supporting that frontmatter extension. Hosts must honor these settings to enforce explicit-only discovery.

The eight sampled responses were reviewed for correct terminology, preserved intent, and absence of added requirements. All met those criteria in this sample. See the [full trial record](../../../../docs/evaluation/rephrase/results.md) for methodology and the [validation record](../../../../docs/validation/rephrase.md) for historical checks. Newer [installed-host results](../../../../docs/validation/installation.md) track discovery, dispatch, and behavior separately; the examples alone do not establish host support or improved downstream model accuracy.

The canonical instructions are in [SKILL.md](SKILL.md). No runtime tools or dependencies are required.
