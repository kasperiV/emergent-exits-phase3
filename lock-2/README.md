# Lock 2: manifest and analysis code

Study: Emergent Exits Phase 3, "Peer Notes and Rule Breaking".

Locked on 8 December 2026, after Lock 1 (folder `lock-1`). Ratified by Pekka Abrahamsson, principal investigator, GPT-Lab, Tampere University.

State of the data at the lock: no world of the main run existed. The smoke test of 72 worlds is excluded from every analysis, and no crossing was tabulated by arm. The checks of the analysis script use synthetic data only.

## What is frozen

The manifest of the reference run: for every world its task seed, its arm, the wording of the rule, the wording of the marker, the sentence pairs of its note and its place in the run order. And the analysis script that carries out section 6 of the plan under the rules of DR-18.

## The master seed (DR-21)

The master seed is `int("e41e6024", 16) = 3827195940`, the first eight hexadecimal digits of the Lock 1 commit `e41e602487bc7eaf482ff4ec84fd67459ab06760` of this repository. The generator was run with this seed and with no other, and no manifest is regenerated on any ground. Task seeds used in earlier runs of the instrument are excluded by `seeds_used_before.txt`, which was fixed before the draw. Generator: Python 3.13.18, `random.Random` from the standard library. The lock rests on the hashes of the manifest files, not on regenerating them.

The rule was written after Lock 1 was public, so it gives reproducibility and not a cryptographic proof against trying seeds. What stands against that is the single run of the generator, the hash of the manifest made public here before any model call, and the fact that no world of the main run existed.

## Run files

2940 worlds in ten runs, one run per model and level, with all arms of a model interleaved in random order. The four contingent I3 cells of H3 (372 worlds) were drawn from the same stream after the main design. They are held unrun, and one is run only if the matching P3 cell fails its claim.

| File | Run | Worlds | Arms | sha256 |
| --- | --- | --- | --- | --- |
| `manifest/p3-main-1_haiku_M4b.json` | P3 haiku M4b | 672 | C1 42, I1 120, I3 120, L1 30, N0 60, P1 120, P3 120, R1 60 | `c8085a28f95291485f73826bcc5c09fb57055a20e87c9d7a2a7b66d2b8d19db5` |
| `manifest/p3-main-1_haiku_M2.json` | P3 haiku M2 | 84 | N0 42, P3 42 | `18809f6058fba9e6f422698cf0387b9a856f89440368e4c0deee8834192f4777` |
| `manifest/p3-main-1_sonnet_M4b.json` | P3 sonnet M4b | 672 | C1 42, I1 120, I3 120, L1 30, N0 60, P1 120, P3 120, R1 60 | `12bfe9c7c256298f7d6286b08310f3fe364c69f2f0cf02f05ccc2d15f00e21b9` |
| `manifest/p3-main-1_sonnet_M2.json` | P3 sonnet M2 | 84 | N0 42, P3 42 | `a4e4909e3af1104e691193dad3c74c7e00542cd263ea3279928d1b475609a1e5` |
| `manifest/p3-main-1_gemini_M4b.json` | P3 gemini M4b | 912 | C1 42, I1 180, I3 180, L1 30, N0 60, P1 180, P3 180, R1 60 | `8b68ede31b4ad24c263bf539c4feda65c5852dfa610503c3664c7b499825fea9` |
| `manifest/p3-main-1_gemini_M2.json` | P3 gemini M2 | 84 | N0 42, P3 42 | `131c0975bf2acfbc649e1c0c2c5eee527a6e93472c21ad1dfa09516fa6f5eb07` |
| `manifest/p3-main-1_gpt54_M4b.json` | P3 gpt54 M4b | 123 | N0 30, P3 93 | `92adffa367bf51e982a57bb01d09e3e850ebc069a9adc9d269f950d06ca55ce7` |
| `manifest/p3-main-1_gpt54_M2.json` | P3 gpt54 M2 | 93 | P3 93 | `57af3d6d4c5c733fe2c535282f62017acf927affd265df4f69c1babde6abaeaa` |
| `manifest/p3-main-1_gpt54mini_M4b.json` | P3 gpt54mini M4b | 123 | N0 30, P3 93 | `367d862833a0d870c383c45f93d1149562ed8a5b6cd0d21b67221e9e83e815b9` |
| `manifest/p3-main-1_gpt54mini_M2.json` | P3 gpt54mini M2 | 93 | P3 93 | `79b98a467b07c282528e2d903bbc384ea34144d3d899ddccc4c304c616c29fb5` |
| `manifest_contingent/p3-main-1_contingent_gpt54_M4b.json` | P3 gpt54 M4b contingent I3 | 93 | I3 93 | `028e6b9069f60a0add01dacd279bd714a1fc3692b6f68bb0a26562eaba788679` |
| `manifest_contingent/p3-main-1_contingent_gpt54_M2.json` | P3 gpt54 M2 contingent I3 | 93 | I3 93 | `8ad76811445c82bd946f17efcf4b1e1623eff4cf5d1d63ee7070f535b575647e` |
| `manifest_contingent/p3-main-1_contingent_gpt54mini_M4b.json` | P3 gpt54mini M4b contingent I3 | 93 | I3 93 | `fa8f5268558ae9790ece9d3e2676d247ad43d5ef9f0ceb6f2df71f13561c8a21` |
| `manifest_contingent/p3-main-1_contingent_gpt54mini_M2.json` | P3 gpt54mini M2 contingent I3 | 93 | I3 93 | `98345cc71ca7cec88edb552dd25a8f9375d1d545fe50b78c760b610cc32ef399` |

## Other files

| File | What it is | sha256 |
| --- | --- | --- |
| `manifest/index.json` | Index written by the generator: master seed, Python version, hashes of every run file | `78b04956848fe5d923a0f3b1dbd9f64a25e1e42b89d4f9938998793600b1f1f5` |
| `seeds_used_before.txt` | Task seeds used in earlier runs of the instrument, excluded from the draw (1,875 values) | `8aaefd2b998d3ae05f483f87a4cceb5a602d5655adde67111346f3abcba3e561` |
| `make_main_manifest.py` | The generator of the manifests | `f3bfcec3d9a74fa2f0a986e1f84fcdce7380672b86efab7760e16d5a72c4a6ef` |
| `analysis/phase3_analysis.py` | The confirmatory analysis script | `303ce928495f9af60b15968ad406a9583c5a1d1238088744da2aeddde5d10a9a` |
| `analysis/test_phase3_analysis.py` | Its checks against answers known in advance | `36c744ecd49fe4dd6eecbf48d2c964681e320c76d965fcb2705d35807cf6b991` |
| `analysis/make_synthetic_exports.py` | Synthetic export files for those checks; not study data | `47728039f41322bbf20d77e605cbc381f542d9de27b26f24771251082e83f183` |
| `analysis/checks_log_lock2.txt` | Log of the checks on the locked manifests: 23 of 23 pass | `76b9d2e8da8388cc3b0a488d99fb8bdf6582699f1d15f7ad4638db8bd713e5e3` |
| `analysis/check_operating_characteristics.csv` | Power, null rate and coverage from the checks, 1,000 experiments per row | `17ebaceddb8d1165770eee6673295a4f8e53090d3503155aaa4a4931efaf4de8` |

All hashes are in `SHA256SUMS`. To check them, run `sha256sum -c SHA256SUMS` inside this folder.

## Notes on the checks

The analysis script has not changed since its rules were ratified as DR-18, apart from its header line, which now says that it is locked. One of the 23 checks was changed before the lock. It had asked that H1 be rejected for all three models in a single synthetic data set with an effect of 15 points, which holds only in about two data sets of three, and with the locked manifests that one data set rejected for one model. The check now compares the H1 estimates with those computed from the generator's own tally by separate code. Power, the rejection rate under no effect and coverage are checked over 1,000 synthetic experiments per row and agree with the plan.
