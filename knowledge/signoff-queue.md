# Sign-off queue (ADR-0006)

Agents do not sign. No finding in this corner has evidence_level E3/E4 or external: ok. No finding has signed_by set.
The items below are CANDIDATES only. They need signatures of kapustin and banchenko before any E3/E4 or external: ok is set.

| id | what a signature would decide | why it is a candidate | blocker |
|---|---|---|---|
| f-p2-density-results-osf-registration-readme-only | E3 (pre-registered) for the density hypothesis | The study states an OSF registration (osf.io/vxkum). | The registration text is stated only in README; the in-repo preregistration file was committed after the data. Owner must confirm the OSF timestamp against the data date. |
| f-p2-density-results-prereg-timing-unsettled | E3 vs not E3 | Timing of registration against data is unsettled. | Needs the OSF registration date from the owner. |
| f-p5-notes-pseudorep-study-osf-registration-claim | E3 | Same OSF claim, seen in the literature notes. | Same as above. |
| f-p2-density-results-count-ch17-plus83, f-p2-density-results-count-ch21-minus21, f-p2-density-results-count-ch19-equals-control, f-p2-density-results-percycle-rank | E2 confirmation (reproducible from data) | Shown on data (E2, agent-set after semantic pass). | A human should re-run results/cv_analysis and confirm. Not E3/E4: no independent replication exists. |

No candidate for E4 or external: ok at this time (the study has no independent replication and no documented external peer review).
