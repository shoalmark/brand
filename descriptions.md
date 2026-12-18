# Describing shoalmark

Ready to paste. Each description matches what a reader can open and verify today:
- **`hail v0.2.0`** (`hail/2-draft`, rules-version 1): the open protocol specification, conformance vectors, Lean 4 proofs, compiled `hail` CLI (`0.2.0`), and agent skills;
- **`shoalmark/skills`** (`v2.0.0`): eleven agent skills across two plugins (`hail` `2.0.0` and `shoalmark` `2.0.0`);
- **`shoalmark`** (`v0.20.3`): the earlier Markdown work-item tracker, maintained as-is while new work goes to `hail`.

## One line (74 characters)

> Give agents the work. Keep the decision. Open agent coordination over Git.

## Short (54 words)

> shoalmark builds **hail**, an open protocol, deterministic CLI, and set of agent skills for people and AI agents to
> coordinate through plain text in a separate Git record. No signing keys are required to start, no dedicated server is
> required, and every hand-off, check, and human decision stays inspectable. The final word stays yours.

## Long (108 words)

> shoalmark builds **hail** (`v0.2.0`, `hail/2-draft`), an open protocol, deterministic command-line tool, and set of
> agent skills for people and AI agents working across tools and machines. Every hand-off, review, and human decision
> lives as a plain-text file in a separate Git record — no files, commits, or hooks are added to your project during
> setup, and no signing keys are required to start. Protocol checks, authority rules, and record replay run outside the
> model in the `hail` CLI (compiled binaries; CLI source is not public). The specification, 786 conformance cases,
> Lean 4 proofs (150 theorems, 616 of 786 cases), and agent skills are public under `Apache-2.0 OR MIT`.

## Links

| | |
|---|---|
| The site | https://shoalmark.tools |
| The blog | https://shoalmark.tools/blog/ |
| The organization | https://github.com/shoalmark |
| `hail` protocol specification | https://github.com/shoalmark/hail |
| `hail` CLI releases & binaries | https://github.com/shoalmark/hail-releases |
| `shoalmark/skills` (`v2.0.0`) | https://github.com/shoalmark/skills |
| `hail` conformance vectors | https://github.com/shoalmark/hail-vectors |
| `hail` Lean 4 proofs & oracle | https://github.com/shoalmark/hail-proofs |
| Earlier `shoalmark` tracker (`v0.20.3`) | https://github.com/shoalmark/shoalmark |
| This press kit | https://github.com/shoalmark/brand |

## Where each claim is shown in public

| Claim | Shown in |
|---|---|
| Give agents the work. Keep the decision. | `shoalmark.tools` hero and organization lockup |
| No signing keys required to start; separate Git record; opt-in cryptographic signing | `shoalmark.tools`, `shoalmark/hail` README, `shoalmark/skills` README |
| Protocol checks, authority rules, and replay run deterministically outside the model in the `hail` CLI | `shoalmark.tools`, `shoalmark/hail` README and `llms.txt`, organization profile README |
| Enforcement boundary: `hail` checks authority against its record; repo permissions, keys, and deploy controls enforce actions outside it | `shoalmark.tools`, `shoalmark/hail` README, `shoalmark/skills` README |
| 786 record cases; 150 Lean 4 theorems; 616 of 786 cases held by the Lean oracle (23 rules unmodelled; `hail/2-draft` not locked) | `shoalmark/hail`, `shoalmark/hail-vectors`, `shoalmark/hail-proofs` |
| `Apache-2.0 OR MIT` on spec, vectors, proofs, and skills; `hail` CLI binaries notarized on macOS, unsigned on Linux/Windows, CLI source not public | `shoalmark/hail-releases`, `shoalmark/hail`, `shoalmark/skills`, organization profile README |
