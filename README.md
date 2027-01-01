# The volume limit for cancellative semigroups of polynomial growth

> Update (1 January 2027): we do not claim that this result is new. It may have been known before, and its novelty has not been established.

R. Grigorchuk (arXiv:1111.0512) asked whether lim γ_S(n)/n^d exists for a finitely generated cancellative semigroup S of polynomial growth of degree d. We give a proof that it does and that it is positive, with a formula for the limit: [G:N]·vol(B)/covol(N), where G is the group of left quotients, N a torsion-free nilpotent normal subgroup of finite index and B an explicit limit shape.

- `PROOF.md`: full proof, prior work, inputs used.
- `check.py`: exact counts on four examples (`python3 check.py`; evidence only).
- `review-calculations/`: calculations of a separate AI review (commutator identity up to length 5; four more examples, predictions written before counting; one of them, Heis⋊Z/3 with {x, t}, converges slowly and is only consistent with the prediction).

Status: AI-assisted, reviewed by a separate AI agent, which found no error. No human expert has checked it. Novelty is not established. The proof relies on Grigorchuk's 1988 theorem and on Gromov's theorem. Nothing is formalised in Lean.

Cyrus White (whiteshade15)
