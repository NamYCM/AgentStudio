# Write QA Doc

1. Resolve the document root using [Records](Records.md). IF `QADoc/README.md` exists, read it and relevant guides; ELSE discover the feature directly.
2. After testing each feature, create or update `QADoc/<feature>/<subfeature>/README.md`; omit unnecessary subfeature levels. Cover every feature tested in this assignment.
3. Write numbered prerequisites, starting state, exact launch/test commands, navigation, clicks/inputs, expected behavior per check and reset steps. Use IF/ELSE for alternate flows. IF testing is command-only, document commands and expected behavior; ELSE include interaction steps.
4. IF automation cannot perform a step, include the manual procedure and required access; ELSE document the usable method. Omit execution results, logs and run history; normal review evidence stays in existing task records.
5. Create or update `QADoc/README.md` with feature names and relative guide links. IF an area needs an intermediate index, link it and its children. Coordinate shared-index ownership under [Ownership](Ownership-and-Editor.md).
6. Verify affected procedures and links. Include guide paths in the QA handoff.
