<<<<<<< HEAD
# DispatchAssist Mini — LLM Structured Extraction + Eval Harness

**Educational project only. Not connected to any real emergency service and
not intended for real emergency use.**

## What this is

A minimal pipeline that takes fictional emergency-call transcripts and uses
an LLM with **structured outputs** (a fixed JSON schema, not free-form text)
to extract incident details: type, location, injuries, hazards, missing
information, and uncertain information.

It also includes a small **evaluation harness** that scores the model's
output against hand-written expected answers, so the project demonstrates
not just "call an LLM" but measuring whether the LLM is actually right.

## Why structured output

Asking a model to "summarize this call" produces inconsistent, hard-to-use
text. Instead, this project defines a strict schema (`schemas.py`) and forces
the model's response to conform to it. This makes the output directly usable
by downstream code (a UI, a database, a test) and makes it possible to
evaluate specific fields instead of grading free text.

## Files

- `schemas.py` — the `IncidentReport` Pydantic schema
- `transcripts.py` — 6 fictional call transcripts (no real people, places, or numbers)
- `extract.py` — runs every transcript through the LLM and saves `results.json`
- `evaluate.py` — compares results against hand-written expected answers, prints an accuracy report

## Setup

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=your_key_here
```

## Run it

```bash
python extract.py     # produces results.json
python evaluate.py    # prints field-level accuracy report
```

## Example evaluation output

```
collision_001      incident_type        expected=vehicle_collision   got=vehicle_collision  OK
collision_001      injuries_reported    expected=True                 got=True               OK
...
Field accuracy: 11/12 (91.7%)
```

## Design decisions

- **The model never makes a dispatch decision.** It only extracts and flags
  uncertainty; a human would review everything before any action is taken.
- **Missing information is tracked explicitly**, not silently dropped —
  the schema requires the model to say what it *doesn't* know.
- **Evaluation only checks fields where exact matching is fair** (category,
  booleans, counts). Open-ended fields like `summary` are not scored with
  exact-match, since that would penalize valid paraphrasing.

## Evaluation findings

Running the pilot eval (4 scored scenarios, 12 fields) surfaced one
mismatch: `location_confirmed` for `collision_001` was expected `False`
but the model returned `True`.

Investigating the raw output showed the model wasn't wrong so much as
**consistent with a different, equally reasonable reading of an
under-specified schema**. It correctly extracted the location text
("gas station on Fifth and Main"), separately flagged unrelated details
as missing/uncertain (injury severity, whether anyone was trapped), and
never treated the location itself as incomplete anywhere in its output.
The original field description — *"True only if the caller explicitly
confirmed the location"* — didn't distinguish between:

- the caller **stating** a specific location once, vs.
- the caller **verifying** a location after being asked to confirm it
  (e.g. a dispatcher reading it back)

The model used the first reading; my hand-written expected answer
assumed the second. That's a schema ambiguity I introduced, not an
extraction failure.

**Fix:** tightened `location_confirmed` in `schemas.py` to explicitly
require a verification step (caller agreeing to a read-back), and to
state that a single unprompted mention should be scored `False` even
if the location sounds specific. Re-running after the fix should
resolve this mismatch without changing any other field.

This is the main reason I treat "field accuracy: 11/12" as a finding
to interrogate rather than a headline number — a small eval set means
a single ambiguous label can swing the score by ~8 points, and the
more useful output of running an eval is catching spec problems like
this one, not just producing a percentage.

## Known limitations

- No audio input yet — transcripts are provided as text.
- No human-review UI yet — corrections aren't captured.
- Evaluation set is small (4 scored scenarios) and hand-written by me, not
  independently validated.
- `location_mentioned` and `hazards` are not scored quantitatively since
  they're open-ended lists; a real eval would need semantic matching.
- Open question I haven't resolved yet: on `collision_001`, the model
  returned an empty `hazards` list despite a stalled/non-moving vehicle
  in the roadway after a crash — arguably a hazard to other traffic. Not
  clear yet whether this is appropriate conservatism (don't invent hazards
  not explicitly named by the caller) or under-extraction. Would need a
  larger eval set with an explicit hazard-recall rule to say for sure.

## What I'd add next

- A human review step that lets a reviewer edit/approve/reject each field
  and stores both the original and corrected output
- Speech-to-text so calls can be actual audio, not just text
- A larger evaluation set (20+ scenarios) with adversarial cases
  (contradictory info, background noise, info revealed late)
- Semantic (not exact-match) scoring for open-ended fields like hazards
=======
# dispatch-mini
LLM structured-extraction pipeline with an automated evaluation harness — fictional emergency-call transcripts, Pydantic schemas, and field-level accuracy scoring. Educational only.
>>>>>>> ad94b9450c93cf811a98d199f887ad55ba9df2b9
