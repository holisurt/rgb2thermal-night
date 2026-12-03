# Phase-3 execution lessons

1. Architecture/config equality does not establish weight identity. Hash the actual checkpoint file before loading and bind output provenance to that hash.
2. A generation manifest is not sufficient evidence of a frozen image set. Validate one-to-one sample IDs, run/config/split/seed identity and every generated PNG hash before evaluation.
3. Never change packages while a process using them is alive. Mixed-version DataLoader workers can fail even after the main package import succeeds.
4. Native-library import failures can be host Application Control restrictions, not Python dependency resolution problems. Diagnose the loader error; never disable security policy to recover a research run.
5. Check a detector's checkpoint fitness implementation. The library default can combine AP50 and AP50:95 even when the registered selection criterion is AP50:95 alone.
6. Bind resume to an immutable mode/seed/config/split/class/initializer/code/gate signature. An arbitrary last.pt is not an authorized resume target.
7. Pilot artifacts must identify the code/config actually executed. Preserve old evidence and rerun after consequential wrapper changes.
8. Concurrent GPU pilot startup affects elapsed timing. Mark contention explicitly and use sequential full execution for uncontended measurements.
9. Script entrypoints must insert the implementation root before package imports when invoked by file path. Verify --help with the exact launch form.
10. Read timing from its dedicated runtime artifact, not from an audit manifest that does not contain elapsed seconds. Preserve the executed renderer source when correcting a report presentation field.
