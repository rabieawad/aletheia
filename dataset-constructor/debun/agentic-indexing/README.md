# debun/agentic-indexing

An **experiment**: instead of fixed rules, Claude (the agent) chose by hand which files of each version to
fingerprint, after reviewing each library's versions group by group. These scripts support that review and build
the database from its picks. The reported results do not depend on it.

| File | What it does |
|---|---|
| `overview.py` | per library and major.minor group: its versions, sources, current pick and candidate files (for the review) |
| `picks.py` | the hand picks, as rules per library, version group and source |
| `apply.py` | applies the picks to every version -> `selection-hand.json` and a report |
| `explicit.py`, `mark.py` | the stricter variant: one line per version in `explicit.tsv`, each decided in the review |
| `units_hand.py` | the function units of the hand-picked database, all sources together |
| `prepare_marvin_hand.py` | the upload set for Marvin with that database |
| `react_dom.py` | experiment: react indexed together with react-dom of the same version |
| `prop_graph.py` | experiment: version evidence from the order of property names (minifiers keep them) |
