# Describing shoalmark

## One line (76 characters)

> Give agents the work. Keep the decision. Enjoy what you accomplish together.

## Short (60 words)

> Give agents the work. Keep the decision. Enjoy what you accomplish together. shoalmark builds hail, an open protocol, a deterministic command-line tool, and agent skills for people and AI agents to coordinate through plain text in a separate Git record. You can start without signing keys or a dedicated server, and every recorded hand-off, check, and human decision stays inspectable.

## Long (99 words)

> Give agents the work. Keep the decision. Enjoy what you accomplish together. shoalmark builds hail, an open protocol, deterministic command-line tool, and set of agent skills for people and AI agents working across tools and machines. Hand-offs, reviews, and human decisions are stored as plain-text files in a separate Git record, including when the people involved own different repositories. You can start without signing keys; cryptographic signing and hardware signing are optional. The hail command-line tool runs protocol checks, checks authority rules, and checks the record outside the model. Agents do the work, and people keep the final word.

## Links

| | |
|---|---|
| The site | https://shoalmark.tools |
| The blog | https://shoalmark.tools/blog/ |
| The organization | https://github.com/shoalmark |
| hail protocol specification | https://github.com/shoalmark/hail |
| Latest hail command-line tool | https://github.com/shoalmark/hail-releases/releases/latest |
| Agent skills | https://github.com/shoalmark/skills |
| hail conformance vectors | https://github.com/shoalmark/hail-vectors |
| hail Lean 4 proofs and oracle | https://github.com/shoalmark/hail-proofs |
| This press kit | https://github.com/shoalmark/brand |

## Where each claim is shown in public

| Claim | Shown in |
|---|---|
| Give agents the work. Keep the decision. Enjoy what you accomplish together. | `shoalmark.tools` hero, the hero lockup in `shoalmark/brand`, and the organization profile README |
| No signing keys required to start; separate Git record; optional cryptographic signing | `shoalmark.tools`, `shoalmark/hail` README, `shoalmark/skills` README |
| Protocol checks, authority rules, and record checks run deterministically outside the model in the hail command-line tool | `shoalmark.tools`, `shoalmark/hail` README and `llms.txt`, organization profile README |
| hail checks authority against its record; repository permissions, keys, and deployment controls enforce actions outside it | `shoalmark.tools`, `shoalmark/hail` README, `shoalmark/skills` README |
| `Apache-2.0 OR MIT` on the specification, vectors, proofs, and skills; hail command-line binaries notarized on macOS and unsigned on Linux and Windows; command-line source is not public | `shoalmark/hail-releases`, `shoalmark/hail`, `shoalmark/skills`, organization profile README |

## Reference: releases and conformance (checked 30 Dec 2026)

| Item | Reference | Source |
|---|---|---|
| hail command-line tool | `hail-v0.2.4`; writes and reads `hail/2-draft`, rules-version 1; gives the expected result on all 786 record cases of `shoalmark/hail-vectors` at `v0.2.0` | [hail-v0.2.4](https://github.com/shoalmark/hail-releases/releases/tag/hail-v0.2.4) |
| Agent skills | `shoalmark/skills` `v2.0.5`; requires hail `>= 0.2.4, < 0.3.0` | [skills v2.0.5](https://github.com/shoalmark/skills/releases/tag/v2.0.5) |
| Conformance files | 14,896 files in the `v0.2.0` suite; 15,076 files under `hail-2/` on the default branch, which also adds 33 cases for rules-version 2. The Lean figures below refer to the 786 rules-version 1 record cases only. | [v0.2.0 vectors](https://github.com/shoalmark/hail-vectors/tree/v0.2.0), [vectors on the default branch](https://github.com/shoalmark/hail-vectors) |
| Lean 4 proofs | 150 public theorems; the oracle holds 616 of 786 record cases; 9 cross-area exceptions and 23 unmodelled rules (161 cases); `hail/2-draft` is not locked | [hail-proofs](https://github.com/shoalmark/hail-proofs) |
| Earlier tracker | `shoalmark` `v0.20.3`; not part of this rollout | [shoalmark v0.20.3](https://github.com/shoalmark/shoalmark/tree/v0.20.3) |
