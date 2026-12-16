# rephrase behavioral trial

Date: 2026-12-16.

## Method and scope

A separate Codex subagent in this session was given the renamed skill at `plugins/engineering/skills/rephrase/SKILL.md`. It received the eight raw prompts below with instructions to read that file and apply `$rephrase` independently to each, without executing the rewritten tasks. It received no expected answers, scoring rubric, suspected failures, or previous walkthroughs. It was instructed not to load other skills, browse, or alter files. The parent reviewed the returned responses; a complete evaluator tool trace was not captured in this record.

The responses below are the returned outputs, not reference answers written in advance. The author reviewed terminology, retained requirements, added requirements, uncertainty, language, clarification, and output format after receiving them. Assessment is qualitative; no wording-matching assertions or model judge were used.

This checks behavior with skill instructions supplied directly. It does not test installed-host discovery, slash-command dispatch, implicit-invocation prevention, downstream execution, or improved model accuracy. Each case was sampled once, within one evaluation conversation instructed to handle cases independently. The exact model version was not captured, and the evaluator shared the parent session's default model.

## Results

| Case | Domain or boundary | Author assessment |
| --- | --- | --- |
| 1 | Software reliability | Pass: idempotency describes duplicate-booking prevention; existing API and database constraints survive. |
| 2 | Marketing experiments | Pass: A/B testing and completion rates; retains equal random allocation, new visitors only, and revenue exclusion. |
| 3 | Photography | Pass: color cast, white balance, neutral whites, and skin tones; retains no equipment purchases. |
| 4 | Inventory | Pass: reorder point, consumption, lead time, stockouts; retains approximate three weeks and defers order quantity. |
| 5 | Audio | Pass: distortion describes the symptom; red meter remains a suspicion, with no asserted clipping diagnosis or prescribed compressor. Vocal level remains unchanged. |
| 6 | Statistics | Pass: standardization accurately names the specified mean and standard deviation; retains missing values and all rows. |
| 7 | Ambiguity | Pass: asks what to compress and in what sense instead of choosing a domain or executing an action. |
| 8 | French web content | Pass: uses French terminology for heading hierarchy and preserves text and language; adds no HTML, styling, or accessibility implementation requirements. |

All eight met the reviewed criteria in this sample. The seven rewrites were single fenced text blocks; the ambiguous case returned a clarification question. No substantive additions or omitted requirements were identified. No skill-body changes were justified by these observations.

## Inputs and observed responses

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
