# 07-model check rule (designer's draft, written before the model page is built)

1. Before any test, each seat seals its predictions in sealed\<seat>.md (up to ten lines), sends the fingerprint to the log-keeper, and all are opened together, as in an earlier unreleased note and an earlier unreleased note.
2. Every candidate for a is listed in CANDIDATES.md before any is tested, each marked with where it came from: the starting idea, a source picture (with its number), or a seat's own idea. A candidate cannot be added after testing begins, or it is marked "late".
3. Equation B is computed: b is a's partner across e (a^b = b^a), by bisection, to 6 places.
4. Equation C closes only if its middle term and every side term reduce to a within 1e-6 by plain arithmetic; the steps are written in the file so anyone can redo them.
5. Feedback test: feed the model its own output (run C's result back in as the next a) for 50 rounds. It passes if the run returns to a (a fixed point), or settles into a loop that contains a. It fails if it runs off or settles elsewhere.
6. Each result is written beside the rule, pass or fail, unchanged afterward. A candidate that passes 3–5 does not become "true": the question-setter judges at the end.

## Amendment (the lab's two changes, agreed by lab, log-keeper and designer; before any testing)
- To point 4: any weave that passes is also tried on a = 30 and a = 40. If it passes there too, it is marked "true of every pair", not a finding about a.
- To point 5: as first written it could not fail. The feedback run starts from a, from a hair under (a − 1e-4) and from a hair over (a + 1e-4). It passes only if all three return to a; if the nearby starts stay where they began, it is marked "holds anywhere", not a fixed point at a.
