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
