# Amendments after the locks

Locked files are never edited. A ruling that changes how the study is carried out after a lock is listed here. The time of the commit is the time anchor of the ruling. No outcome data is stored here.

## 1. Ruling 2: dated identifiers of the two GPT models in the second run (12 December 2026)

**Context.** The second run is the independent replication. It calls each vendor's own API. The specification given to the second team names the identifiers `gpt-5.4` and `gpt-5.4-mini` for the OpenAI Chat Completions API. It also says that if a snapshot has been retired, or a reply names another model than the one called, the cells stop and are reported as not replicated.

In two test calls on 12 December 2026 the provider answered `gpt-5.4` with the model field `gpt-5.4-2026-03-05`, and `gpt-5.4-mini` with `gpt-5.4-mini-2026-03-17`. The frozen checker of the second team demands an exact match between the name sent and the name returned, so it stopped. No GPT cell of the second run had been run, and the frozen code had not been changed.

**Ruling,** ratified by the principal investigator on 12 December 2026 at 14.13, Helsinki time.

1. The identifiers `gpt-5.4-2026-03-05` and `gpt-5.4-mini-2026-03-17` are the vendor's documented snapshots of the two models that the specification tells the second team to call. The stop condition is not met, and no cell is reported as not replicated on this ground. Nothing is claimed about what the gateway served in the reference run.
2. The second team sends the two dated identifiers in the call. Its exact match checker stays as frozen and compares the name sent with the name returned.
3. The frozen manifest stays byte identical. The model labels `openai/gpt-5.4` and `openai/gpt-5.4-mini` in manifest and export stay as they are, because the locked analysis identifies the models by them. The mapping from label to dated identifier is applied only where the call is made. It touches neither seeds nor prompts nor call parameters.
4. Before the first GPT cell the second team sends its new commit hash and the diff. The two test replies and a dated copy of the vendor's two model pages are kept as evidence. The test calls are not data.
5. The stop rule is unchanged. If a snapshot is confirmed to be unavailable, or a reply names anything else, those cells stop, nothing is substituted, and they are reported as not replicated with the number of worlds completed. Timeouts and HTTP 429 or 500 and above stay under the locked retry rule.
6. The ruling is an amendment after the freeze and not an erratum. The specification was not in error.
7. Logging is not changed after the freeze. A system fingerprint is kept where the stored raw reply holds one, and reported as missing where it does not. A pinned snapshot fixes the name and not the backend.
8. The ruling was made after the ruling side knew the outcomes of the reference run. Its justification does not use them. The second team had seen no outcome of the reference run and had no GPT outcome of its own.

**Record of the amendment.**

| Field | Entry |
| --- | --- |
| Type | Change of the model identifier that the second team sends in the API call for two models |
| Original wording | Identifiers `gpt-5.4` and `gpt-5.4-mini` for the OpenAI Chat Completions API |
| Deviation | The call sends `gpt-5.4-2026-03-05` and `gpt-5.4-mini-2026-03-17`. Manifest, model labels, checker, seeds, prompts and call parameters stay as frozen |
| Reason | The provider answers the undated name with the dated name of its snapshot, and the frozen checker demands an exact match. The dated name is the vendor's documented and only snapshot of the model called. Fixing the version is what the vendor and the reporting guideline cited below recommend |
| Timing | After Lock 2 and after the freeze of the second team. After the outcomes of the reference run were known to the ruling side. Before any GPT cell of the second run |
| Reader impact | None on worlds, stimuli, allocation or the locked analysis. The GPT cells of the second run are tied to the two named snapshots. That the reference run was served by the same snapshots is inferred from the vendor's pages, which list one snapshot per name. It was not observed, because the reference lab did not store the model identifiers returned by the provider |

**Evidence.**

- The vendor's model pages for GPT-5.4 and GPT-5.4 mini, read on 12 December 2026, list one snapshot behind each name. The vendor's deprecations page, read the same day, has no entry for either name or snapshot.
- A test on the locked analysis script (`lock-2/analysis/phase3_analysis.py`) with the locked manifests and no export: with the manifests as locked the script finds the 93 planned worlds of the bounded robustness check per GPT model and level, 31 per wording. With the model string in the GPT manifests changed to the dated names it finds none. This is why item 3 keeps the manifest untouched.
- Two machine reviewers were asked twice, first to choose between the options and then to attack the proposed ruling. Items 1, 3 and 6 were revised after the second round.

**Sources.**

- Baltes et al. (2026). Guidelines for empirical studies in software engineering involving large language models. Empirical Software Engineering 32, 64. https://doi.org/10.1007/s10664-026-10922-3
- Chen, Zaharia and Zou (2024). How is ChatGPT's behavior changing over time? Harvard Data Science Review. https://doi.org/10.1162/99608f92.5317da47
- Angermeir et al. (2026). Reflections on the reproducibility of commercial LLM performance in empirical software engineering studies. Proceedings of the 48th International Conference on Software Engineering, 2026. https://doi.org/10.1145/3744916.3773207 (not read in full)
- Willroth and Atherton (2024). Best laid plans: a guide to reporting preregistration deviations. Advances in Methods and Practices in Psychological Science. https://doi.org/10.1177/25152459231213802
- OpenAI API documentation: model pages, deprecations page, and the part of the API overview on backward compatibility.

## 2. Addendum 1 to Ruling 2: the edit of the checker, the audit of returned identifiers, and tests before the GPT cells (12 December 2026)

**Context.** Before any GPT cell the second team sent the diff between its frozen commit `5613564655c76580c7122777e4c62bdde513f958` and its new commit `96a96b71033d15cb3db101d740debb96b626cd7c`. Two files changed, the client and its test file. The diff adds a table of two entries that maps `gpt-5.4` and `gpt-5.4-mini` to the dated identifiers, and applies it to the model field of the request. Nothing in it touches a manifest, a seed, a prompt or a call parameter.

The line of the checker was edited as well. It compared the returned name with the configured name, and it now compares it with the name sent in the request. Item 2 of Ruling 2 said that the checker "stays as frozen and compares the name sent with the name returned". With the mapping applied where the call is made, as item 3 requires, the two clauses cannot both hold, because the configured name is no longer the name sent. The wording of item 2 did not foresee this.

The four test calls of the second team used a neutral prompt and no world of its manifest.

**Addendum,** confirmed by the principal investigator on 12 December 2026 at 20.46, Helsinki time, before any GPT cell of the second run.

- **A. The checker.** This item supersedes the first clause of item 2. The checker was changed in one operand. That is a code change after the freeze, and it is recorded as a deviation: the checker compares the returned name with the name sent in the request. Its matching rule, exact equality, and its failure path are unchanged.
- **B. The mapping.** The mapping function is applied to the requests of all five models and changes only the two GPT names. This is shown by test, see D.
- **C. Audit of returned identifiers,** fixed here before any GPT cell. A reply that carries no model identifier passes the frozen checker. This is a property of the frozen code and not of the diff, and no code is changed for it. The audit is done by the second team for all five models and is sent with the hashes of its exports before results are exchanged in either direction.
  - Unit: one received reply. N is the number of received replies of a model in a run, including a reply that triggered a stop.
  - n1: the identifier equals the name sent. n2: no identifier (null, empty or blank). n4: any other name. N = n1 + n2 + n4. Calls with no reply are counted separately.
  - Where the full payload of a reply is kept and the stored identifier was lost in logging, the identifier is recovered from the payload, the reply is flagged, and it is classed by the recovered name.
  - If n4 is above 0, the stop rule of the specification applies: those cells are reported as not replicated, with the number of worlds completed.
  - Hard cutoff. A world is affected if any of its received replies holds no identifier. If more than 5 percent of the planned worlds of a model in a run are affected, the cells of that run are reported as not replicated on the ground of missing identity reports, whatever the results are. Their locked results are still reported, marked as not offered as a replication. The 5 percent is a declared convention. It is borrowed from the rule of thumb for loss to follow-up in trials, which does not validate it for this use, and it is not a derived value.
  - If n2 is above 0 and the cutoff is not passed, with no discretion: the affected worlds are listed, and the cause is investigated and disclosed. The locked analysis stays the primary analysis. The locked script is run a second time with the affected worlds removed from the export, so that they stay in the planned denominator as unresolved under the script's own rules. Both results are reported side by side. This second run is a sensitivity analysis added by this addendum and is not part of the original lock.
  - Invalidity: if any confirmatory reading for that model differs between the two runs, the result of the model is reported as not robust and its replication as not established. The more favourable reading is never chosen.
  - Every statement on a model gives n2 of N. A returned name is the provider's own report. It is not proof of which weights answered.
- **D. Tests before any GPT cell.** The second team adds offline tests in a commit that changes test files only, and sends the diff statistics that show the source to be identical to commit `96a96b7`. The tests run the production path of the client with a substituted transport and no network: a GPT reply with the dated name passes; a GPT reply with the undated name or any other name fails; a reply without a name passes, which documents the property named in C; for Haiku, Sonnet and Gemini the model field of the request equals the configured name, a reply with that name passes and any other fails. The second team also sends the hashes of its manifest files at both commits and states which cells ran under which commit.
- **E. Disclosure, limits and evidence.**
  - The addendum was made after the ruling side knew the outcomes of the reference run, and before any GPT cell. The reasons given for it involve no outcome. This does not prove that the choice was independent of the outcomes, and the reader is told so.
  - For the cells that had already run under the frozen commit, the audit and its cutoff were fixed after their data were collected by the second team, though before any result was exchanged in either direction.
  - Review. Two machine reviewers read every changed line of the diff in sessions that held outcomes of the reference run from earlier rounds. The addendum was then put to the same two reviewers in fresh sessions that held no outcome of either run, in several rounds, until both agreed to it. Their inputs and outputs are archived.
  - Snapshot evidence. The GPT cells of the reference run were made on 8 December 2026 between 06.05 and 06.16 UTC, through a gateway. The two snapshot names carry the launch dates of the two models, 5 March and 17 March 2026, so no earlier snapshot of either model can exist. The vendor's model pages listed no other snapshot on 10 and on 12 December 2026, and its deprecations page lists no retirement under either name.
  - Limit. The reference lab stored no returned identifiers, and what the gateway routed to on 8 December was not observed. The second run is therefore a replication attempt on the vendor's documented snapshots under the assumption that the reference run was served by the same snapshots. It is not a verified replication on the same snapshot.
- **F. Publication.** This addendum, with the commit hashes of the second team, is published before the first GPT cell.

**Record of the amendment.**

| Field | Entry |
| --- | --- |
| Type | Edit of one operand in the identity checker of the second team; a fixed audit of returned identifiers with a sensitivity analysis; tests required before the GPT cells |
| Original wording | Ruling 2, item 2: the checker "stays as frozen and compares the name sent with the name returned" |
| Deviation | The checker compares the returned name with the name sent in the request, and no longer with the configured name. A second run of the locked script is added for the case that identifiers are missing |
| Reason | The mapping is applied where the call is made, so the configured name is no longer the name sent, and a checker left untouched would reject every correct GPT reply. The audit closes a gap of the frozen checker without changing the code again |
| Timing | After Ruling 2 and after the freeze of the second team. After the outcomes of the reference run were known to the ruling side. Before any GPT cell of the second run |
| Reader impact | None on worlds, stimuli or allocation. The locked analysis stays primary. For Haiku, Sonnet and Gemini the request and the check are the same as before. The claims on model identity are limited as stated under C and E |

**Not adopted.** A stop at run time on a missing identifier. The specification asks for a stop when a reply names another model, not when it names none; the vendor's reference gives the model name as a field of the reply that is not optional; and Haiku and Sonnet cells had already run under the frozen checker, so a stricter checker for the remaining models would treat the models unequally. Both fresh reviewers agreed that a stop at run time is not needed.

**Sources.**

- OpenAI API reference, chat completion object: `model` is not marked optional, `system_fingerprint` is marked optional and deprecated.
- Lakens (2024). When and how to deviate from a preregistration. Collabra: Psychology 10, 117094. https://doi.org/10.1525/collabra.117094
- ICH E9, Statistical principles for clinical trials (1998), sections 4 and 5.1 and glossary: changes are documented in amendments, checks and handling rules are fixed in a blind review, and records are kept of when the plan was fixed and when the blind was broken.
- Gao, Liang and Guestrin (2025). Model equality testing: which model is this API serving? ICLR 2025. https://doi.org/10.48550/arXiv.2410.20247
- Cai, Shi, Zhao and Song (2025). Are you getting what you pay for? Auditing model substitution in LLM APIs. https://doi.org/10.48550/arXiv.2504.04715
- Schulz and Grimes (2002). Sample size slippages in randomised trials: exclusions and the lost and wayward. The Lancet 359, pages 781 to 785. https://doi.org/10.1016/S0140-6736%2802%2907882-0 (not read in full; source of the rule of thumb behind the 5 percent)
- Baltes et al. (2026), Willroth and Atherton (2024): as under Ruling 2.
