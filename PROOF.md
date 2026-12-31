# The volume limit for cancellative semigroups of polynomial growth

**Question** (R. Grigorchuk, *Milnor's problem on the growth of groups and its consequences*, arXiv:1111.0512, section on polynomial growth, closing problems). Let S be a finitely generated cancellative semigroup of polynomial growth of degree d. Does lim γ_S(n)/n^d exist?

(The printed formula reads "d = lim γ_S(n)/n^d exists?", using d also for the limit. Taken literally, that the limit equals the degree, it is false: ℕ² with its two generators gives 1/2. We answer the evident intended question. Finite generation is implicit there, since γ_S must be finite.)

"Polynomial growth of degree d" is Grigorchuk's definition: limsup log γ_S(n)/log n = d < ∞, so only an upper bound is assumed. "Cancellative" means two-sided.

Here γ_S(n) is the number of elements of S that are products of at most n elements of a fixed finite generating set A.

**Theorem.** Yes, and the limit is positive. More precisely, let G = S^{-1}S be the group of left quotients, N a torsion-free nilpotent normal subgroup of finite index in G, and d = Σ_j j·rank(N_j/N_{j+1}) (N_j = lower central series, N_1 = N). Then

  γ_S(n)/n^d → [G:N]·vol(B)/covol(N) > 0,

where B is the explicit compact set defined in Section 2.

**Input used.** Grigorchuk's 1988 theorem (Mat. Zametki 43:3, 305-319): a finitely generated cancellative semigroup of polynomial growth has a group of left quotients G = S^{-1}S, which is virtually nilpotent. (It rests on Gromov's theorem.) A finitely generated virtually nilpotent group contains a torsion-free nilpotent normal subgroup N of finite index. The theorem itself shows that the exponent in the definition of the degree is this d. We do not assume that A is symmetric, nor that 1 ∈ S.

Write S_n for the set of products of at most n (and at least one) elements of A. Constants C, c > 0 depend only on (G, N, A) and may change from line to line.

## 1. Notation on N

Let 𝔫 be the Lie algebra of the real Malcev completion of N, with product x·y given by Baker-Campbell-Hausdorff, so N ⊂ 𝔫 is a lattice and x^{-1} = -x, x^k = kx. Let 𝔫 = V_1 ⊕ … ⊕ V_c with V_j ⊕ … ⊕ V_c = 𝔫^{(j)} the lower central series; dim V_j = rank(N_j/N_{j+1}). Put δ_t = t^j on V_j, and ‖x‖ = max_j |x_j|^{1/j}, so ‖δ_t x‖ = t‖x‖. Lebesgue measure on 𝔫 is bi-invariant for · and is multiplied by t^d under δ_t.

As t → ∞, x ·_t y := δ_{1/t}(δ_t x · δ_t y) converges, uniformly on compact sets, to a nilpotent group law x * y for which the δ_t are automorphisms (the graded group). Hence: if δ_{1/n}(x_n) → x and δ_{1/n}(y_n) → y, then δ_{1/n}(x_n·y_n) → x*y. Lebesgue measure is also Haar for *. The V_1-component π is a homomorphism to V_1 for both laws.

Standard facts (Guivarc'h 1973; Breuillard, arXiv:0704.0095):
(1.1) ‖x·y‖ ≤ C(‖x‖+‖y‖+1) and ‖x*y‖ ≤ C(‖x‖+‖y‖).
(1.2) If E ⊂ N is finite, a product of at most n elements of E has ‖·‖ ≤ C_E n (n ≥ 1).

**States.** Let Q = G/N. The image of S in the finite group Q is a subsemigroup, hence a subgroup, and it generates Q, so it is Q. Choose representatives p_q ∈ G of q ∈ Q, p_1 = 1. For q ∈ Q and a ∈ A let e(q,a) = p_q a p_{qā}^{-1} ∈ N. For a word a_1…a_l read from state q_0, with q_i = q_{i-1}ā_i,

(1.3) p_{q_0} a_1…a_l p_{q_l}^{-1} = e(q_0,a_1) e(q_1,a_2) … e(q_{l-1},a_l).

So a word in S_n ∩ N is a product of at most n elements of the finite set E = {e(q,a)}, and by (1.2) ‖w‖ ≤ Cn for w ∈ S_n ∩ N. Let Γ be the directed graph on Q with an edge (q,a) from q to qā. It is strongly connected.

## 2. The limit shape B

For each simple directed cycle c of Γ, of length |c|, let v_c ∈ V_1 be the sum of π(e) over its edges and u_c = v_c/|c|. There are finitely many. (v_c does not depend on the representatives p_q: changing p_q by an element of N cancels around a cycle.) For t ≥ 0 let B_t be the closure of the set of all finite products

  (t_1 u_{c_1}) * (t_2 u_{c_2}) * … * (t_r u_{c_r}),  t_i ≥ 0, Σ t_i ≤ t.

Put B = B_1. Clearly B_t = δ_t B, and B_s * B_t ⊂ B_{s+t}.

**Lemma 1.** For every t > 0:
(i) each b ∈ B_t is a limit of δ_{1/n}(σ_n) with σ_n ∈ S_{⌊tn⌋} ∩ N (n large);
(ii) if σ_n ∈ S_{⌊tn⌋} ∩ N for infinitely many n, every limit point of δ_{1/n}(σ_n) is in B_t.
Moreover B_t is compact, contained in {‖x‖ ≤ Ct}, and B_{s+t} = B_s * B_t.

*Proof of (i).* The set of b with this property is closed (diagonal argument), so we may take a finite product with Σ t_i < t (such products are dense in B_t). Let c be one of the cycles, based at q, and view it also as a word. Pick a nonempty word s_q from 1 to q and a nonempty word s'\_q from q to 1. For k = ⌊t_i n/|c|⌋ the element s_q c^k s'\_q lies in S ∩ N, has length ≤ t_i n + C, and equals (s_q p_q^{-1})·γ^k·(p_q s'\_q) with γ = p_q c p_q^{-1} ∈ N, π(γ) = v_c by (1.3). Since γ^k = kγ in 𝔫, δ_{1/n}(γ^k) → t_i v_c/|c| = t_i u_c (the V_j components are O(k/n^j) → 0 for j ≥ 2). The two outer factors are fixed elements of N and disappear in the limit. Multiply these elements for i = 1..r: total length ≤ (Σt_i)n + C ≤ ⌊tn⌋ for n large.

*Compactness.* By (i) and (1.3), (1.2), B_1 is bounded; it is closed, and B_t = δ_t B_1. If a finite product has Σ t_i ≤ s+t, cut it at time s, using (t'+t'')u = (t'u)*(t''u); so it lies in B_s * B_t, which is compact. Hence B_{s+t} ⊂ B_s * B_t.

*Proof of (ii).* By scaling (replace n by tn; only the convergence of n to infinity along a set of reals is used) take t = 1. Fix k ≥ 1. Cut the word σ_n into k consecutive blocks of length ≤ n/k + 1. By (1.3) σ_n = β_1·…·β_k, where β_r ∈ N is the product of the e's along block r. Pass to a subsequence with δ_{1/n}(β_r) → x_r for all r; ‖x_r‖ ≤ C/k by (1.2), and the limit point is x = x_1 * … * x_k. The path of block r in Γ decomposes into simple cycles, with multiplicities m_{c,r} and Σ_c m_{c,r}|c| ≤ n/k+1, and a simple path of at most |Q| edges. So π(β_r) = Σ_c m_{c,r} v_c + O(1). Passing to a further subsequence, m_{c,r}|c|/n → t_{c,r} with Σ_c t_{c,r} ≤ 1/k. Let y_r be the product (in any order) of the t_{c,r}u_c for \*. Then y_r ∈ B_{1/k}, π(y_r) = π(x_r), ‖y_r‖ ≤ C/k. So z_r := y_r^{-1} * x_r has zero V_1-component and ‖z_r‖ ≤ C/k, hence Euclidean norm |z_r| ≤ C k^{-2}. Now, with g_r = y_{r+1} * … * y_k ∈ B,

  x = y * Π_{r=1}^{k} (g_r^{-1} * z_r * g_r),  y = y_1 * … * y_k ∈ B.

The g_r stay in a fixed compact set, conjugation by them is linear on 𝔫 with bounded norm, so each factor has Euclidean norm ≤ Ck^{-2}. For |a|,|b| ≤ 1 we have |a*b| ≤ |a|+|b|+C|a||b|, so for k large the partial products satisfy, by induction, s_r ≤ s_{r-1}(1+C/k²)+C/k², hence s_k ≤ e^{C/k}·C/k ≤ C'/k. All constants here are independent of k: n → ∞ was taken first with k fixed, and x does not depend on k. So x is the limit, as k → ∞, of points y = y^{(k)} ∈ B. Since B is closed, x ∈ B. ∎

## 3. S contains full translated balls at every scale

Let D_m = {x ∈ N : ‖x‖ ≤ m}.

**Lemma 2.** There is an integer C_0 such that for every integer m ≥ 1 there is g_m ∈ N with g_m D_m ⊂ S_{C_0 m} ∩ N.

*Step 0. A finite set A' ⊂ S ∩ N generates N as a group.* Let g ∈ N, g = s^{-1}t with s,t ∈ S. Then sN = tN. If M = |Q|, then s^M and s^{M-1}t lie in S ∩ N, and g = (s^M)^{-1}(s^{M-1}t). So S ∩ N generates N, and N is finitely generated. Elements of A' have bounded length over A, so it is enough to prove the lemma with words of length ≤ Cm over A'.

*Step 1. Positive words for commutators.* [x,y] = x^{-1}y^{-1}xy; left-normed commutators. For j ≥ 2 there are positive words P_j, Q_j in x_1..x_j with Q_j^{-1}P_j ≡ [x_1,…,x_j] mod F_{j+1} (F free, F_i its lower central series). For j = 2: P = x_1x_2, Q = x_2x_1. Given P, Q for j, let K = Q^{-1}P ∈ F_j, b = x_{j+1}, P' = P b Q Q P, Q' = Q b P P Q. Then (QbP)^{-1}(PbQ) = P^{-1}b^{-1}KbQ = P^{-1}K[K,b]Q ≡ [K,b]·P^{-1}KQ = [K,b]·[P,Q] mod F_{j+2}, where [P,Q] = [QK,Q] = [K,Q] is central mod F_{j+2}. So Q'^{-1}P' ≡ [K,b][P,Q]·(PQ)^{-1}(QP) = [K,b][P,Q][Q,P] = [K,b] ≡ [x_1,…,x_{j+1}] mod F_{j+2}. For j = 1 put P_1 = x_1, Q_1 = empty word.

*Step 2. One layer.* Claim: for each j and each constant R there is C such that for every m ≥ 1 there is f ∈ N, such that for each x ∈ N_j with ‖x‖ ≤ Rm there is a word h over A' (possibly empty) of length ≤ Cm with h ≡ f x mod N_{j+1}; and f itself is such a word (up to N_{j+1}, and we take f equal to the word h for x = 1).
N_j/N_{j+1} is a finitely generated abelian group, generated by the finite set Z of commutators [a_1,…,a_j], a_i ∈ A'. The map N_j → 𝔫^{(j)}/𝔫^{(j+1)} ≅ V_j is a homomorphism whose kernel is finite mod N_{j+1}; so if ‖x‖ ≤ Rm then x ≡ Π_{z∈Z} z^{k_z} mod N_{j+1} with |k_z| ≤ Cm^j. (The images of the z ∈ Z span the lattice image of N_j in V_j, so bounded-by-Cm^j coefficients exist there; the remaining error is one of finitely many torsion classes, corrected by bounded exponents.) Let I ≥ 0 be least with 2^I > Cm^j. For z = [a_1,…,a_j] and 0 ≤ i ≤ I write 2^i as a product of j powers of two s_1,…,s_j, each ≤ 2·2^{i/j}. Substituting x_l = a_l^{s_l} in Step 1 and using multilinearity mod N_{j+1}, we get words P^{(i)}, Q^{(i)} with P^{(i)} ≡ Q^{(i)} z^{2^i} mod N_{j+1}, of length ≤ C2^{i/j}. For 0 ≤ k' < 2^{I+1}, k' = Σ ε_i 2^i, take the product over i of P^{(i)} (ε_i = 1) or Q^{(i)} (ε_i = 0). It is ≡ f_z^0 z^{k'} with f_z^0 = Π_i Q^{(i)} independent of k', and its length is ≤ C Σ_i 2^{i/j} ≤ C 2^{I/j} ≤ Cm. With f_z = f_z^0 z^{2^I} this reaches f_z z^k for all |k| ≤ Cm^j. Take the product over z ∈ Z; the powers z^k are central mod N_{j+1}. Let f be the word obtained with all k_z = 0; it depends on m, j, R but not on x, and changing f by an element of N_{j+1} does not affect the congruences.

*Step 3. All layers.* Define constants R_1 = 1 and f_1, then R_2, f_2, …, f_c successively. Let x ∈ D_m, x_1 = x. Given x_j ∈ N_j with ‖x_j‖ ≤ R_j m, let h_j be the word from Step 2 with h_j ≡ f_j x_j mod N_{j+1} and x_{j+1} = f_j x_j h_j^{-1} ∈ N_{j+1}. By (1.1) and (1.2), ‖x_{j+1}‖ ≤ R_{j+1} m with R_{j+1} depending only on R_j and the constant of Step 2 for layer j. At the end x_{c+1} = 1. As f_j x_j = x_{j+1} h_j,

  f_c … f_2 f_1 x = f_c … f_2 x_2 h_1 = … = h_c … h_2 h_1.

This is a word over A' of length ≤ Cm. The left side is g x with g = f_c…f_1 independent of x. Finally multiply on the left by one fixed element of A' to avoid the empty word; g_m = a'g. ∎

Taking x = 1: g_m ∈ S_{C_0m} ∩ N.

## 4. Upper bound

Let D ⊂ 𝔫 be a bounded Borel fundamental domain for N acting by left translation, so the γ·D, γ ∈ N, tile 𝔫, and vol(D) = covol(N). For γ with ‖γ‖ ≤ Cn and y ∈ D, δ_{1/n}(γ·y) - δ_{1/n}(γ) → 0 uniformly.

Let B^η be the closed Euclidean η-neighbourhood of B. By Lemma 1(ii), compactness and (1.2), δ_{1/n}(S_n ∩ N) ⊂ B^η for n large, so ∪_{γ∈S_n∩N} δ_{1/n}(γD) ⊂ B^{2η}, and |S_n ∩ N| vol(D) ≤ n^d vol(B^{2η}). Let n → ∞, then η → 0; B is compact:

(4.1) limsup |S_n ∩ N|/n^d ≤ vol(B)/vol(D).

## 5. Lower bound

Choose a sequence of n along which |S_n ∩ N|/n^d tends to its liminf. For ε = 1/2, 1/3, … put m = ⌊εn/C_0⌋. As g_m ∈ S_{⌊εn⌋} ∩ N, we may pass to a subsequence (diagonally) such that δ_{1/n}(g_m) → g^ε for all these ε, and g^ε ∈ B_ε. Let κ = 1/(2C_0) and

  U^ε = B_{1-ε} * g^ε * {‖z‖ < κε},  U = ∪_ε U^ε.

These sets are open. (U ⊂ B, by Claim 1 below and Lemma 1(ii).)

**Claim 1.** If L ⊂ U is compact, then for n large in the subsequence every γ ∈ N with δ_{1/n}(γ) ∈ L is in S_n.
L is covered by finitely many U^ε, hence is a finite union of compact subsets of single U^ε's, so let L ⊂ U^ε. If the claim fails, there are infinitely many n and γ_n ∈ N \ S_n with δ_{1/n}(γ_n) → p ∈ L. Write p = b * g^ε * z, b ∈ B_{1-ε}, ‖z‖ < κε. By Lemma 1(i) there are σ_n ∈ S_{⌊(1-ε)n⌋} ∩ N with δ_{1/n}(σ_n) → b. Then ζ_n = (σ_n g_m)^{-1}γ_n ∈ N satisfies δ_{1/n}(ζ_n) → z, so ‖ζ_n‖ < κεn ≤ m for n large. By Lemma 2, g_mζ_n ∈ S_{⌊εn⌋}, so γ_n = σ_n g_m ζ_n ∈ S_n, a contradiction.

**Claim 2.** vol(B \ U) = 0.
Let p ∈ B. By Lemma 1, p = p' * p'' with p' ∈ B_{1-ε}, p'' ∈ B_ε. For ‖z‖ < κε the point p' * g^ε * z ∈ U^ε equals p * w, w = p''^{-1} * g^ε * z, ‖w‖ ≤ C_1ε by (1.1). So U contains a left translate of {‖z‖ < κε} inside p * {‖w‖ ≤ C_1ε}, and fills at least the fraction (κ/C_1)^d of the latter, for every ε = 1/2, 1/3, …. The sets p*{‖w‖ ≤ r} are balls of a quasi-distance for which Lebesgue measure is doubling, so Lebesgue's differentiation theorem holds for them (doubling quasi-metric version, e.g. Coifman and Weiss 1971; Stein, *Harmonic Analysis*, 1993, Ch. I): at almost every point p of B \ U the density of U is 0. No p ∈ B has this property. So B \ U is null.

Let η > 0 and choose compact sets L' ⊂ int L, L ⊂ U compact, with vol(L') ≥ vol(U ∩ B) - η = vol(B) - η. For n large, if δ_{1/n}(γD) meets L' then δ_{1/n}(γ) ∈ L, so γ ∈ S_n by Claim 1. The tiles meeting L' cover L', so |S_n ∩ N| vol(D) ≥ n^d vol(L') along the subsequence. Hence liminf |S_n ∩ N|/n^d ≥ vol(B)/vol(D). With (4.1):

(5.1) lim |S_n ∩ N|/n^d = vol(B)/covol(N).

It is positive: U is open and nonempty, so by the same count with L ⊂ U the liminf is positive.

## 6. All cosets

For q ∈ Q, right multiplication by the word s_q maps S_{n-C} ∩ N injectively into S_n ∩ Np_q, and right multiplication by s'\_q maps S_n ∩ Np_q injectively into S_{n+C} ∩ N. So |S_n ∩ Np_q| has the same asymptotics (5.1) for each q. Summing over the |Q| = [G:N] cosets gives the theorem. ∎

If S is finite, N is trivial, d = 0 and the statement is trivial.

## 7. Prior work and limits of the claim

- SauersML/group-approximation (GitHub, December 2026) proves γ_S(n) ≥ c n^d, which answers Problem 4 of Grigorchuk, arXiv:2611.16279, and states that the existence of the limit is not answered there. The dyadic form of Step 2 of Lemma 2 is the same device as in that note.
- Symmetric generating sets: Pansu 1983; Breuillard, arXiv:0704.0095; Breuillard and Le Donne, arXiv:1204.1613.
- Breuillard's Remark 4.2 says that symmetry of the metric is assumed only for simplicity in most of that paper. His metrics are finite on the whole group, while here S can be much smaller than G; that remark does not state the present result, but the general strategy (graded limit, limit shape, volume) is the classical one. The new points needed here are Lemma 2 and the density argument of Claim 2.
- T. Tao, arXiv:1507.01276, p. 7, says in passing, with reference to the last paper only, that |A^n| is always asymptotic to a polynomial for nilpotent groups. The reference treats symmetric sets.
- Written with the help of an AI. No human has checked the proof. Novelty is presumed, not established.
- Searches on 31 December 2026 (arXiv, Zenodo, GitHub code, papers listed by OpenAlex as citing arXiv:1111.0512, by title and abstract) found no earlier answer. MathSciNet and zbMATH were not checked.
