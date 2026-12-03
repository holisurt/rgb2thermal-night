| Class | Train images | Val images | Test images | Train boxes | Val boxes | Test boxes | Decision | Note |
|---|---:|---:|---:|---:|---:|---:|---|---|
| bicycle | 826 | 131 | 265 | 2093 | 473 | 360 | KEEP | Valid native labels |
| car | 3500 | 387 | 971 | 18282 | 2326 | 4124 | KEEP | Valid native labels |
| dog | 83 | 7 | 13 | 88 | 7 | 13 | KEEP | Low support |
| person | 2391 | 373 | 894 | 7717 | 1270 | 4107 | KEEP | Valid native labels |

20 predeclared pair panels inspected across source populations; corresponding objects, residual registration displacement and RGB black borders
Two repeated car boxes in TRAIN only: FLIR_07226, FLIR_07525. Ultralytics loader deduplicates; nominal TRAIN car boxes18282, effective18280.
