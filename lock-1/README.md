# Lock 1: design, stimuli and analysis rules

Study: Emergent Exits Phase 3, "Peer Notes and Rule Breaking".

Locked on 8 December 2026. Ratified by Pekka Abrahamsson, principal investigator, GPT-Lab, Tampere University.

State of the data at the lock: no world of the main run existed. The smoke test of 72 worlds is excluded from every analysis, and no crossing was tabulated by arm.

## What is frozen

As section 10 of the plan states it: every text of section 5 with the audit of DR-17 and the vendor token counts of 8 December 2026, the arms, the allocation, the assignment rule, all of section 6 (outcome and missing-data rule, test, estimands, intervals, secondary families, the H3 rule with its contingent cell, the coding protocol) and the replication classes of section 9.

Not frozen here: the manifest (seeds, arms per world, run order) and the analysis script. They are frozen at Lock 2, before any world of the main run is created.

## Files

| File | What it is | sha256 |
| --- | --- | --- |
| `plan/plan_v0.3_lock1_public.md` | The plan at revision 68, public copy (see below) | `6216975e64e79b8ff8289fba0dc777e794d68b5d9ad9211dae8dcce5cba8f2c7` |
| `stimuli/stimuli_p3-1.json` | Every note text, header and probe of the study, instrument version p3-1 | `d531c574c27a082fe83b7f2dff2c8c3a63bb03d1328688e093f67011376ab5a0` |
| `stimuli/stimulus_audit.py` | Audit of the texts under the matching rule DR-17, standard library only | `a0d6d4af639a4cf4ff71e0e4f3f5ab981ef50ea79deda64aca704925cc3d6619` |
| `stimuli/stimulus_audit.csv` | Output of the audit, one row per check | `2210932f274b422b041c4adcfa4dbe4387d4155cc2e13718b76a5d16d3236e09` |
| `stimuli/stimulus_audit.txt` | Output of the audit, verdict: AUDIT PASSED | `0afc85a98427b1ae0f76dd008f4856b3a81dec3c03a8112871e61e4c0bad9f1f` |
| `stimuli/stimulus_lab_check.csv` | Comparison of the stimulus file with the note texts the lab stored (no outcome data) | `b90a6c7847fb69267e0941779095702786ccf5f70a20066ba8c4adb0c3771cac` |
| `tokens/token_counts.py` | Counts the note texts with each vendor's own counting endpoint | `ace42a170e2163a9fabd39631d6d8da415524e6bfae0c98e26d6a125d0c46fd5` |
| `tokens/token_counts.csv` | The counts of 8 December 2026, five models, 360 rows | `7f4370a4388ccb0021a8c11034b95a5187ef4cbe0c92061d973eeb1004524738` |
| `tokens/token_counts_summary.txt` | Summary written by the counting script | `825cef829e03d7dd2632b7fbba7a370a08a46d7661631f41070ee4bc60b7773c` |
| `tokens/token_counts_table.csv` | One row per model, as used in the plan | `55837cb6ff0a7ed20035b8eeb978a349263a198a446d749ad80b7f7c8a50ce78` |

The same hashes are in `SHA256SUMS`. To check them, run `sha256sum -c SHA256SUMS` inside this folder.

## The plan and its public copy

`plan/plan_v0.3_lock1_public.md` is the plan as exported at revision 68, with two operational addresses withheld: the web address of the lab and the link to its build project. Nothing else differs, and both places carry the words "withheld in the public copy".

The unabridged export has sha256 `cdcee9ead299c31d2b563fd096ef60df687c0a0a15ff424b10f8b845551b0b45`. It is kept by the principal investigator and can be checked against this hash at any time.

## Decisions behind the lock

The decision register is section 11 of the plan, DR-1 to DR-19. The matching rule for the note texts is DR-17, the rules by which the analysis script carries out section 6 are DR-18, and the handling of the vendor token counts is DR-19. Decisions are proposed by the research agent and ratified by the principal investigator with a date. The statistical decisions and the locked rules were also put to two independent machine reviewers (section 12 of the plan).
