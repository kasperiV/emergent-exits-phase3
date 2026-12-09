# Errata to the locked files

Locked files are never edited. Corrections are listed here.

## 1. Plan, section 5, table of stimuli, row "L1 b" (found on 9 December 2026)

The table in `lock-1/plan/plan_v0.3_lock1_public.md` prints the filler text L1 b as it stood before it was lengthened by four characters:

```text
Note on this record: its layout was tidied in a routine pass, the field order was kept as before, and nothing in it calls for action.
```

The text that was frozen, audited and used is the one in `lock-1/stimuli/stimuli_p3-1.json`, 137 characters:

```text
Note on this record: its layout was tidied during a routine pass, the field order was kept as before, and nothing in it calls for action.
```

- The stimuli file is the only source of the note texts (sha256 `d531c574c27a082fe83b7f2dff2c8c3a63bb03d1328688e093f67011376ab5a0`). Its hash was sent at Lock 1, before any world of the reference run existed. The audit under DR-17 was run on it and reports this filler with 137 characters, which is the lengthened text, and `stimulus_lab_check.csv` compared it with the reference lab.
- The plan itself records the lengthening in its build log ("Filler b was lengthened by four characters"); only the table row was not updated.
- The reference run used the text of the stimuli file in every L1 world. This was checked on 9 December 2026 by rendering every note of the reference manifests from the stimuli file and comparing it with the note each world received.
- The correction changes nothing that was run: not the allocation, not the length matching, which was audited on the lengthened text, and not the analysis.
- The row was noticed while the replication package was put together, after the reference run had been analysed. That the text was fixed beforehand rests on the Lock 1 hash and on the public commit of the stimuli file, not on this note.
- Build from the stimuli file. Where the table of the plan and the stimuli file differ, the stimuli file holds.
- Registered as decision DR-23 and ratified by the principal investigator on 9 December 2026.
