# A causal three-node network outside the single-scheme class

**PC-007958. Local research draft, 26 December 2026.**

## Result and scope

We use the overlap rule in the question. An earlier result can select the scheme at a later node if the later interaction zone meets the total future of the earlier processing zone. Selection applies to the whole scheme. Under that rule, closure fails even for the summed channel.

**Theorem.** Take the mass-one real Klein–Gordon vacuum net on all of two-dimensional Minkowski space. There is a three-node network of normal Fewster–Verch (FV) instruments with the following properties.

* Only the two early nodes need probes. Each probe is an independent copy of the same free field. The late node uses a smooth classical source, with identical connected support in every branch.
* The effective instrument is local and satisfies past support non-increase (PSNI) with respect to the union of the three interaction zones.
* The distance of its summed channel from every single FV channel is at least \(1-1/\sqrt{2}\) in the induced operator norm on maps on \(B(\mathcal H)\). The competing probe and compact coupling zone are arbitrary. This also rules out a single realization of the full outcome tuple.

In fact for each finite nonsignalling table \(P\) there is such a causal network with lower bound \(\operatorname{dist}(P,C_{\rm qc})\) in maximum row \(\ell^1\) distance. Here \(C_{\rm qc}\) is the set of tables from commuting families of POVMs on a common Hilbert space. The displayed numerical bound uses the binary Popescu–Rohrlich (PR) table. With larger finite alphabets the three-node lower bound approaches the largest possible value, two.

**Relation to prior work.** Q. Qian's Commons contribution #6743 already identified failure under the overlap rule via a channel allowing direct signalling. The additional point here is that imposing PSNI on the resulting instrument still leaves a counterexample. We also verify the individual FV implementations and use a single connected source region. We use the coupled scalar model of [FV], with a finite readout and a prepared probe state. Bell tests of field channels and the distinction between causality and FV realizability are central in Mandrysch, Simmons and Navascués [MSN]. The issue here is which channels can be built by the *specified adaptive rule*.

The containment condition in [MSN, Sec. IV.3, Theorem 20] would forbid our switch. Section V.3.1 states the overlap prescription, whereas the Bell-test induction in that paper uses a predecessor set defined by containment. Our example explains why relaxing this step matters. It yields no claim of closure or nonclosure under pointwise causal control. It gives no physical protocol to exceed quantum correlations with ordinary causal communication.

## 1. Nodes

Write \(W(f)=e^{i\Phi(f)}\), with \([\Phi(f),\Phi(g)]=iE(f,g)1\), so
\[
 W(f)^*\Phi(g)W(f)=\Phi(g)+E(f,g)1 .
\]
All spacetime test functions are smooth, real and compactly supported. A diamond of radius \(r\) about \((s,y)\) means \(|t-s|+|x-y|<r\). Use sites \(x_A=-1,\ x_B=1\).

At each early site \(X\) use the closed interaction slab and the closed processing diamond
\[
 K_X=[-.060,-.050]\times[x_X-.110,x_X+.110],
 \qquad Q_X=\{|t|+|x-x_X|\le .010\}.
\]
Choose a nonnegative bump \(g_X\) positive at \((0,x_X)\), supported in the concentric open processing diamond of radius \(.005\). Normalize its integral to one and use reflected bumps on the two sides. Write \(D_X\) for the open diamond of radius \(.020\) about \((-.055,x_X)\). This contains the actual coupling support and lies in \(D(\operatorname{int} K_X)\). The two diamonds are spacelike separated.

For input indices \(i=0,\ldots,n_X-1\), measure the spectral bins of the probe field \(\Phi_{\rm p}(g_X)\) centered at \(i\), using nearest integer in that finite list with a fixed rule for ties. This gives a finite PVM, denoted by \(M^X_i\). Write \(\Lambda_{X,i}\) for the instrument on the target and \(\Lambda_X=\sum_i\Lambda_{X,i}\).

Use the linear coupling of [FV, Sec. 4]. For the real field doublet the coupled operator is
\[
 P_b=(\partial_t^2-\partial_x^2+1)I+b(t,x)\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Take \(b=b_X\) a nonnegative smooth product bump, positive throughout
\((-.060,-.050)\times(x_X-.010,x_X+.010)\), zero elsewhere, of integral \(1/2\). This is a smooth normally hyperbolic system. Its local CCR net agrees off the coupling with the free theory by restriction to causally convex regions. The in and out identifications are the ordinary Cauchy matchings. Section 5 verifies normal implementability including the local identifications. Section 6 verifies split.

The scattering automorphism satisfies
\[
 \Theta_X(1\otimes\Phi_{\rm p}(g_X))
   =\Phi(r_X)\otimes1+1\otimes\Phi_{\rm p}(g'_X)
 \tag{1}
\]
for fixed real test functions. Field identities mean identities of the one-parameter Weyl groups and hence their spectral measures. In (1), \(r_X\) has one strict sign throughout the open support rectangle of \(b_X\) and is zero outside its closure. Here is a verification. Solve the advanced equation \(P_b w=(0,g_X)\) with vanishing late data. Integrating the coupled field against \(P_b w\) with an early cutoff, or using the advanced Green identity, gives the incoming free test
\[
   (r_X,g'_X)=(0,g_X)-b_X(w_2,w_1).
\]
Indeed \(w\) is the free advanced solution of this last test, and agrees in the past with the coupled advanced solution used to transport the outgoing observable. On the coupling support, the free advanced solution of \(g_X\) is between \(.49\) and \(.50\). Each point of the coupling support strictly precedes every point of the readout support timelike and the free kernel is \(\tfrac12 J_0(\sqrt{\Delta t^2-\Delta x^2})\) with \(J_0\) the Bessel function of order zero. The argument is below \(.07\), giving the stated bounds by the alternating series. The advanced integral against \(b_X\) has supremum norm at most \(1/4\) on this rectangle, since the free kernel is bounded by \(1/2\) and zero outside the cone. Thus \(\max_i\|w_i\|_\infty\le 2/3\) there, and \(w_2\ge .49-1/6>0\). This proves the sign assertion.

Prepare each independent probe in the normalized vector proportional to \(\rho(\Phi_{\rm p}(g'_X))\Omega_{\rm p}\), for a smooth function supported in \((-1/10,1/10)\) with \(\rho(0)=1\). This vector is nonzero by the centered Gaussian law. This fixed preparation is independent of any later Bell test. The reference vacuum for the net is unchanged.

For output labels \(a,b\) numbered from zero put
\[
 f_B(t,x)=f_A(t,-x),\qquad F_{ab}=(a+1)f_A+(b+1)f_B .
\]
Take \(f_A\) positive throughout
\[
       (1.39,1.41)\times(-1.01,.01)
\]
and zero outside, for example a product of standard flat bumps. The late interaction zone is exactly
\[
 K_C=\operatorname{supp} F_{ab}=[1.39,1.41]\times[-1.01,1.01]
\]
for every branch. Use the displacement \(\Delta_{ab}(B)=W(F_{ab})^*B W(F_{ab})\). This is the source scheme of [MSN, Sec. II], with the scalar probe and the single effect 1. Indeed for a compact source the retarded and advanced particular solutions identify the affine sourced field with the incoming and outgoing free field. Their difference is the causal propagator applied to the source. Choosing its sign according to the displayed Weyl convention gives precisely the shift \(E(F_{ab},h)\) on \(\Phi(h)\). The shift has a normal extension by that Weyl unitary. Put the trivial processing zone at a small closed diamond of radius \(.01\) about \((2,0)\).

Every point of \(\operatorname{supp}f_X\) is strictly to the timelike future of every point of \(K_X\cup Q_X\). The maximal spatial separation is at most \(1.12\) and the time gap at least \(1.38\). In particular a central open part of the late zone lies in both total futures. The far left and right parts are outside the opposite site's future. This is where the node-level overlap rule enters.

To choose a branch with law \(P(a,b|i,j)\), refine each early POVM with an independent seed, replacing each effect by the seed probabilities times that effect. For the binary PR case take two independent fair bits \(r_A,r_B\). Choose \(a=r_A\oplus r_B,\ b=a\oplus ij\). Even retaining their local bits, the enlarged outputs \((r_A,a)\) and \((r_B,b)\) have uniform local marginals independent of the opposite input. The whole-scheme switch still requires both records.

For general nonsignalling \(P\), decompose \(P=\sum_c \lambda_c P_c\) into vertices of the finite nonsignalling polytope. All vertices are rational since the constraints are rational. Take a common denominator \(m\). At \(A\) record \((c,u)\) of law \(\lambda_c/m\) for \(u\in\mathbb Z_m\). At \(B\) record an independent uniform \(v\in\mathbb Z_m\). For each \(i,j,c\) list \(m\) pairs \((a,b)\) with frequencies \(P_c(a,b|i,j)\). The late node chooses the entry indexed by \(u+v\) modulo \(m\). Given the seed at \(A\) alone the output pair has law \(P_c\), and given the seed at \(B\) alone it has law \(P\). The respective local output and seed are jointly independent of the opposite input in either case. For signalling tables used only in the converse of Section 4, the same recipe works with the full table polytope instead. Thus the channel after forgetting the tuple is
\[
 \mathcal N_P=\sum_{ijab} P(a,b|i,j)\,
     \Lambda_{A,i}\circ\Lambda_{B,j}\circ\Delta_{ab}.
 \tag{2}
\]
The two early schemes commute by their spacelike localization and independent probes. Each recorded branch in the actual instrument is the corresponding composition multiplied by the two seed probabilities.


## 2. Why the resulting instrument is causal

Use the PSNI condition of [MSN, Sec. II] with \(K=K_A\cup K_B\cup K_C\). Thus \(R_+\) avoids \(J^-(K)\), \(R_-\) avoids \(J^+(K)\), and \(\overline{R_+}\subset D(R_-)\). We prove
\(\mathcal N_P(\mathcal A(R_+))\subset\mathcal A(R_-)\).
The free vacuum net has double-cone duality, recalled in Section 6. The unitary implementing each early scattering commutes with the doubled algebra on \(D_X^\perp\), since that algebra is fixed. It therefore belongs to the doubled algebra of \(D_X\). In particular \(\Lambda_{X,i}\) has Kraus operators in \(\mathcal A(D_X)\), by taking probe matrix elements after applying the probe effect's square root.

For \(W=W(h)\) with \(h\) supported in \(R_+\) put
\[
 B_{X,i}=W^*\Lambda_{X,i}(W)\in\mathcal A(D_X).
\]
Weyl conjugation preserves every local Weyl algebra, giving this inclusion from the Kraus formula. Locality between the two diamonds gives
\(\Lambda_{A,i}\Lambda_{B,j}(W)=W B_{A,i} B_{B,j}\).
The displacement contributes the scalar
\[
   e^{i(a+1)E(f_A,h)} e^{i(b+1)E(f_B,h)}.
\]

Call \(X\) active if \(E(f_X,h)\ne 0\). Then some point of \(\operatorname{supp}f_X\) precedes a point \(z\) of \(\operatorname{supp}h\), by finite propagation and the out-region condition. Thus \(K_X\subset J^-(z)\). For any \(p\in K_X\) extend an arbitrary past-inextendible causal curve from \(p\) through \(z\) to the future. The full curve must meet \(R_-\), and cannot meet it from \(p\) onward. Hence \(K_X\subset D^+(R_-)\). The central Cauchy interval of \(D_X\) is in \(\operatorname{int}K_X\). By time-slice, every active \(B_{X,i}\) belongs to \(\mathcal A(R_-)\).

For an inactive site the corresponding phase is one. Summing that site's output gives a marginal independent of that site's input, by nonsignalling. With both inactive the sum is one. Consequently only \(\sum_iB_{X,i}=W^*\Lambda_X(W)\) occurs at each inactive site. This operator too is in \(\mathcal A(R_-)\), by time-slice for \(W\) and the single-scheme PSNI property of \(\Lambda_X\) [FV, Prop. 3.1]. Its hypotheses hold for \(R_\pm\) since \(K_X\subset K\). Substitution in (2) and normality prove the required inclusion. On \(\mathcal A(K^\perp)\) all displacement phases are trivial and the two early channels act identically. These are precisely locality and PSNI for the instrument in [MSN].

**Accessible records.** The same support inclusion holds when fixing any subset of the local early records whose respective total processing futures \(Q_X^\vee\) meet \(R_+\), and summing all other outcomes. Use the unnormalized operation for the specified records. In the previous proof also mark each such fixed site active. The central interval of \(D_X\) lies in \(K_X\) and strictly precedes \(Q_X\), since \(.055>.020+.010\). The same curve argument places the interval in \(D^+(R_-)\). With one inactive site, summing the inactive seed leaves the active output independent of the inactive input even given the active seed, by the construction above. With both active no marginal reduction is needed. This proves the inclusion with these records retained. It still uses whole-scheme selection under the overlap rule.

## 3. Recovering the table outside any proposed compact zone

Fix an arbitrary compact set \(K'\). Take \(L>10\) sufficiently large that the thin testing regions below lie entirely before and after \(K'\), respectively. Write \(u=x-t,\ v=x+t\). We give the construction for \(A\) and reflect it for \(B\).

Choose a real test \(k_A\) near \(t=-L,\ u=-.95\) with
\[
 |t+L|<.01,\quad |u+.95|<.02,\qquad E(k_A,r_A)=1 .
\]
To see existence let \(u_0=\inf_{\operatorname{supp} r_A}u=-.96\). Place a positive bump just above \(u_0\) in the given past window. For each contributing future point of \(r_A\), the squared timelike distance from this bump is at most \((2L+1)(u_{\rm bump}^{\max}-u_0)\). This can be arbitrarily small at fixed \(L\). The causal kernel inside the cone is the Bessel kernel of Section 1 up to the overall sign and vanishes outside the cone. This formula follows by inserting the Bessel series in the characteristic initial-value problem. There is a contributing open set, and all contributions have the same sign. Normalize the bump.

Use the future window
\[
       U_A=\{ |t-L|<.01,\quad .35<v<.45\}.
\]
The two past windows are spacelike to one another, as are the two future windows. Each past window is spacelike to the *opposite* future window. For example \(v\) on the past window of \(B\) is at least \(.93\), larger than \(.45\) on \(U_A\), while \(u\) there also exceeds \(u\) on \(U_A\). Both windows at one site avoid the opposite early diamond spacelike, and \(U_A\) is spacelike to \(\operatorname{supp}f_B\). Points of \(U_A\) lie strictly timelike to the future of all of \(K_A\) and of the past window of \(A\). Reflection gives the other statements.

**Separation lemma.** There exist real \(h_{A,n}\) supported in \(U_A\) with
\[
 E(f_A,h_{A,n})=1,\qquad
 \|Eh_{A,n}\|_{C^1(K_A)}+|E(k_A,h_{A,n})|\longrightarrow0.
 \tag{3}
\]
Here \(Eh\) denotes the free causal solution, with the sign fixed by \(E(f,h)=\int f Eh\).

Suppose the first functional were bounded by a constant times the seminorm in (3) on these tests. By applying real Hahn–Banach to the map \(h\mapsto ((Eh,\partial_tEh,\partial_xEh)|_{K_A},E(k_A,h))\), we would have
\[
       E(f_A,h)=T(Eh)+cE(k_A,h)
\]
for a distribution \(T\) of order at most one supported in \(K_A\) and a real constant \(c\). As a distribution on \(U_A\) the right side is a real analytic function. Indeed the kernel there, with the other variable in either compact support, is given by the entire Bessel series in the squared distance, with a constant causal sign. Derivatives in the compact variable preserve local uniform convergence of that series on complex neighborhoods.

The left side vanishes on the open subwindow \(v<.38\), because the smallest \(v\) on \(\operatorname{supp} f_A\) is \(.38\). It is nonzero for \(v\) just above \(.38\). The portion of the source in the causal past then has positive interior, and the squared interval on it is bounded by \((2L+4)(v-.38)\). For fixed \(L\) this again gives a single Bessel sign. The resulting contradiction on the connected window proves unboundedness. Rescale tests to obtain (3).

Let \(\Theta_{\rm e}\) be the product of the two early scattering morphisms on target and both probes. Suppress \(n\) for a moment. At each site write
\[
 \Theta_{\rm e}(\Phi(h_X)\otimes1)
          =\Phi(d_X)+\Phi_{{\rm p},X}(e_X).
 \tag{4}
\]
Here \(d_X,e_X\) may equivalently denote smooth compact Cauchy data in the real one-particle spaces. Only the indicated probe enters since the opposite diamond is spacelike to \(U_X\) and the two scattering morphisms commute. The linear equation of Section 1 and estimate of Section 5 give
\[
       \|d_X-h_X\|_1+\|e_X\|_1\ \longrightarrow 0,
 \tag{5}
\]
where the norm is the free one-particle norm and \(h_X\) in this expression denotes its causal data.

The four target fields with labels \(r_A,r_B,d_A,d_B\) have symplectic pairings tending to zero. Indeed the two original probe readouts commute with both future target fields, and those two target fields commute with one another. Apply (1) and (4). The two transformed target parts \(d_A,d_B\) have vanishing pairing because the probe terms are in distinct copies. Pairings with \(r_X\) are either zero or the negatives of the probe pairings of \(g'_X\) with \(e_X\), which tend to zero by (5).

For each \(n\) take a centered normal target state with variances of all four fields tending to zero. Here is the elementary finite-mode argument. Orthogonally block-diagonalize their real skew pairing matrix. Each nonzero block gives a canonical pair multiplied by \(\sqrt{\lambda}\) for a positive singular value \(\lambda=o(1)\). The remaining linear combinations commute with these pairs and with one another. Take a basis of their span and complete it to canonical pairs in the symplectic orthogonal of the nonzero blocks, by finite symplectic Gram–Schmidt. In the regular Schrödinger representation of this finite symplectic space choose standard centered Gaussians on the nonzero blocks. Choose the other position variances small enough that every original commuting combination has variance at most \(1/n\). The restriction of the regular Fock representation is a multiple of the Schrödinger representation by Stone–von Neumann, so these are normal vector states with an arbitrary fixed multiplicity vector for each \(n\). Transforming back by the orthogonal matrix preserves the sum of variances. This input can depend on \(n,L\) but is common to all settings.

For settings \(i,j\) displace that target state with \(W(ik_A)W(jk_B)\), with \(i,j\) integer labels. The target parts of (1) are now concentrated at \(i,j\), respectively. The probe parts lie within \(1/10\) of zero in the prepared state. Hence the probability of either wrong input bin tends to zero. The displacements shift the \(d_X\) by \(o(1)\) by (3), (5), cross-spacelike separation and continuity of the symplectic pairing for fixed \(k_X\). The probe terms of (4) converge to zero in probability in the fixed probe states. Indeed their Weyl groups converge strongly to the identity for each real parameter by (5), and the characteristic functions converge to that of zero.

At the output use the spectral bins of \(\Phi(h_X)\) centered at the output labels plus one. A given late displacement adds exactly \(a+1,b+1\) to these two fields by (3) and cross-spacelike separation. Before the displacement the fields in (4) converge to zero in probability in the setting-dependent product state. The transformed early readouts and transformed undisplaced outputs commute, since the corresponding probe and target fields commuted before scattering. Thus the joint probability of correct early bins and unshifted future fields within \(1/4\) of zero tends to one by a union bound. On this event the branch selected by the classical refinement decodes exactly. Consequently the Bell experiment on \(\mathcal N_P\) gives tables tending to \(P\). No bound on the energy of the varying tests or input states is needed.

## 4. The obstruction for a single scheme

Let \(\mathcal S\) be a single FV channel with compact zone \(K'\), scattering automorphism \(\Theta\) and arbitrary probe state. Use the experiments of Section 3 with this \(K'\). Denote the output effects by \(H^A_a,H^B_b\), denote the target input unitaries by \(V^A_i,V^B_j\), and suppress tensor identities. In the coupled net the earlier operation on one side is spacelike to the later observable on the other. The in and out identifications followed by the inverse in identification therefore give
\[
 [V^A_i,\Theta(H^B_b)]=[V^B_j,\Theta(H^A_a)]=0.
\]
The two input groups commute across the sites, as do the two transformed POVMs. Hence
\[
     (V^A_i)^*\Theta(H^A_a)V^A_i,\qquad
     (V^B_j)^*\Theta(H^B_b)V^B_j
\]
are cross-commuting POVM families. Their joint table in the undisplaced target state times the probe state is exactly the table from \(\mathcal S\). This uses multiplicativity before tracing out the probe. It does not require a split property of the competing probe.

For every setting the sum of absolute probability errors is at most \(\|\mathcal N_P-\mathcal S\|\). Indeed take the expectation difference on \(\sum_{ab}s_{ab} H^A_a H^B_b\), with the signs of the respective differences. This is a self-adjoint contraction. Taking the limit from Section 3 proves
\[
 \|\mathcal N_P-\mathcal S\|\ \ge\ \operatorname{dist}(P,C_{\rm qc}).
\]
For PR the four signed correlators sum to 4. For commuting binary POVMs the differences of effects give self-adjoint contractions \(A_i,B_j\). In any vector state the CHSH expression is at most
\[
 \|(B_0+B_1)\xi\|+\|(B_0-B_1)\xi\|\le 2\sqrt2
\]
by the parallelogram identity, and GNS gives the same for any state. Each correlator error is bounded by its row error, giving the claimed \(1-1/\sqrt2\). A realization of all tuples by one scheme would yield such an \(\mathcal S\) by summing its probe POVM. This rules out closure for both questions and any localized variant.

**Near-maximal separation.** Use \(d\) parallel PR coordinates as one table. The settings \(i,j\) and outputs \(a,b\) are bit strings of length \(d\), enumerated by integers in the field bins. The condition \(a\oplus b=i\wedge j\) holds with certainty. For a commuting strategy Fourier-expand its winning indicator over the bit strings \(s\). For each character the local POVMs give self-adjoint contractions \(A_i^s,B_j^s\) by weighting outcomes with \((-1)^{s\cdot a},(-1)^{s\cdot b}\). The coefficient matrix \(((-1)^{s\cdot(i\wedge j)})_{ij}\) is a tensor product of \(|s|\) binary Hadamard matrices and \(d-|s|\) all-ones matrices of size two, with norm \(2^{d-|s|/2}\). Pair it with the vector families \(A_i^s\xi,B_j^s\xi\), each of squared total norm at most \(2^d\). Cauchy–Schwarz after averaging over uniform inputs bounds this character's correlation by \(2^{-|s|/2}\). The mean win probability is therefore at most
\[
      2^{-d}\sum_s 2^{-|s|/2}=\left(\frac{1+1/\sqrt2}{2}\right)^d .
\]
On at least one row the sum of absolute errors is at least twice one minus twice this quantity. The same lower bound holds against every single FV channel. The number of nodes and the three interaction regions are unchanged.

**Two further consequences.** Formula (2) makes sense for every finite table, including signalling ones. In this family PSNI holds exactly for the nonsignalling tables. To see necessity, enclose \(U_A\) in the diamond of radius \(.10\) about \((L,-L+.40)\). Take a thin open past rectangle in the ordinary coordinates centered at \((-L,-L+.40)\), of spatial half-width \(2L+.20\) and time half-width \(.01\). Use its open causal hull within the time slab. Its development includes the closed future diamond, and it is spacelike to the \(B\) past window by the positive margin in Section 3. It avoids \(J^+(K)\). PSNI makes every \(A\) marginal independent of the \(B\) input. Reflection and the limit prove necessity.

Further, for any two tables \(P,Q\),
\[
 \|\mathcal N_P-\mathcal N_Q\|
 =\|\mathcal N_P-\mathcal N_Q\|_{\rm cb}
 =\max_{ij}\sum_{ab}|P(a,b|i,j)-Q(a,b|i,j)|.
\]
The same experiments work for both, proving the lower bound. For the upper bound the map on a finite direct sum
\((T_{ij})\mapsto\sum_{ij}\Lambda_{A,i}\Lambda_{B,j}(T_{ij})\) is unital completely positive. Apply its complete contractivity to the weighted differences of displacements in (2). The moving windows in Section 3 give a uniform norm obstruction. They do not by themselves exclude pointwise approximation if the compact zones vary.

## 5. Implementability and the estimate on the early perturbation

We supply details for the normal scattering used in (1) and (4). We use the standard bosonic Shale implementability criterion. Write \(\omega=\sqrt{1-\partial_x^2}\). The real Hilbert space of Cauchy data has norm squared proportional to
\[
    \|\omega^{1/2}q\|_2^2+\|\omega^{-1/2}p\|_2^2 .
\]
Here \(p=\partial_t q\). The complex structure is \(\mathfrak J(q,p)=(-\omega^{-1}p,\omega q)\), extended componentwise. The evolution is the free evolution perturbed by
\[
        V(t)(q,p)=(0,-B(t)q),\qquad B(t)=\begin{pmatrix}0& b(t,\cdot)\\b(t,\cdot)&0\end{pmatrix}.
\]
The perturbation is bounded on the data space, even for any bounded measurable compactly supported \(b\), since \(H^{1/2}\subset L^2\subset H^{-1/2}\). It generates symplectic evolution by symmetry of \(B(t)\). The free evolution commutes with \(\mathfrak J\). In the coordinates \((\omega^{1/2}q,\omega^{-1/2}p)\) the only nonzero perturbation block has Fourier kernel proportional to
\[
      -\frac{\widehat B(t,p-q)}{\sqrt{\omega(p)\omega(q)}} ,
 \qquad \omega(p)=\sqrt{1+p^2}.
\]
Its squared Hilbert–Schmidt norm is bounded by a constant times
\(\|\omega^{-1}\|_{L^2(\mathbb R)}^2\|\widehat B(t,\cdot)\|_2^2\)
by Cauchy–Schwarz on each fixed difference \(p-q\). The bound is integrable in time, and so is its square root. The perturbation in the interaction representation is strongly measurable in the Hilbert–Schmidt norm. In this representation the integral equation for evolution shows that the scattering transformation differs from the identity by a Hilbert–Schmidt operator. Indeed the integrand is the perturbation times the bounded evolution, whose norm is controlled by the exponential of the integrated operator norm. Thus the symplectic map satisfies Shale's criterion, as does its inverse. Both matchings hold in the common normal representation.

For clarity, even local identifications outside the coupling can be made in the von Neumann formulation. Represent the coupled field by propagation from free incoming data. The local algebras are generated by the represented coupled Weyl fields. The smooth normally hyperbolic equation gives finite propagation, locality and time-slice. Fix any open causally convex \(L\) disjoint from the coupling support and put \(\tilde b=b\,1_{J^-(L)}\). This bounded measurable multiplier agrees with \(b\) on the causal past of \(L\) and vanishes in its causal future, since \(J^-(L)\cap J^+(L)=L\). Incoming solutions for this multiplier agree with the original coupled ones in \(L\), and coincide there with the free solutions matched to their outgoing data. Both assertions follow from the free retarded and advanced integral equations, respectively. Iterating the bounded Volterra perturbation from incoming or outgoing data gives the domain-of-dependence statement even at a nonsmooth cutoff. Thus the normal scattering automorphism for \(\tilde b\) sends the free generators in \(L\) to the coupled ones in \(L\). These identifications are compatible on subregions since they agree on the generators. The same cutoff argument for the late classical source uses \(F_{ab}1_{J^-(L)}\). The compact bounded source produces finite-energy Cauchy data by integrating the free energy estimate, so the corresponding Weyl shift is normal.

For use in Section 6, we record another Hilbert–Schmidt estimate. For a smooth bounded matrix multiplier \(O(x)\) constant on each tail, with possibly different tail constants, let \(M_O\) act simultaneously on \(q,p\). Multiplication is bounded on \(H^{1/2}\) and \(H^{-1/2}\) by interpolation and duality. In the same data coordinates the nonzero commutator blocks of \([\mathfrak J,M_O]\) have kernels up to signs and Fourier normalization
\[
 \frac{\omega(p)-\omega(q)}{\sqrt{\omega(p)\omega(q)}}\widehat O(p-q),
 \qquad \omega(p)=\sqrt{1+p^2}.
\]
Factor out \(p-q\) by smooth divided differences. The remaining divided difference is bounded by one. Thus even for different tail constants the delta contribution vanishes and the squared Hilbert–Schmidt norm is bounded by a constant times
\[
 \iint\frac{|\widehat{O'}(p-q)|^2}{\omega(p)\omega(q)}\,dp\,dq
 \ \le\ \|\omega^{-1}\|_{L^2(\mathbb R)}^2\,\|\widehat{O'}\|_2^2 <\infty .
\]
Thus for pointwise orthogonal \(O\) the symplectic data map \(M_O\) is unitarily implementable by Shale's criterion.

For (5) propagate the outgoing data \((Eh,0)\) of the two free species backwards across the slab. Compare coupled and free propagation. Their difference solves the perturbed equation in first-order form with zero final data and forcing \(V(t)\) applied to the free data. This forcing has \(H^1\oplus L^2\) norm at most \(C\|Eh\|_{C^1(K_X)}\) uniformly on the slab. The free group is isometric in the energy norm, and \(V(t)\) is bounded there with integrable bound. Duhamel's formula and Gronwall's inequality bound the data difference on the incoming slice by \(C'\|Eh\|_{C^1(K_X)}\) in this norm, which dominates the one-particle norm. The symplectic identification of smeared fields with causal solutions transports their labels by this backward matching, giving (5). This proof avoids a uniform energy bound on the unperturbed wave.


## 6. Checking the target and probe hypotheses

The standard free vacuum Reeh–Schlieder theorem gives cyclicity on every nonempty open region. Separation on bounded regions follows by taking a spacelike double cone. We give the split argument also for the reading of [MSN, Sec. II] that allows unbounded regions with finitely many connected components. The use of a massive field on the entire \(1+1\) spacetime is useful here.

### Diamonds and wedges

An open diamond or wedge \(S\) has a Cauchy section given, in a suitable inertial frame, by an open interval or half-line \(I\) at \(t=0\). Its real one-particle subspace is the closure of smooth compact Cauchy data on \(I\), by time-slice and finite propagation. The symplectic orthogonal of the data on the open exterior consists of data supported in \(\overline I\). These can be approximated by data strictly inside \(I\). For a bounded interval first dilate slightly toward the midpoint. For a half-line first translate slightly inward. Both operations converge strongly on \(H^{1/2}\oplus H^{-1/2}\). Use smooth truncation at infinity if necessary, followed by mollification inside the available margin. The CCR commutant theorem for real subspaces (Araki) gives \(\mathcal A(S^\perp)'=\mathcal A(S)\).

Let \(R\) be a smaller diamond or like-oriented wedge, strictly inside \(S\) with positive gaps at the finite null-coordinate endpoints of \(S\). The causal shadow \(J(R)\cap\{t=0\}\) has a positive margin inside \(I\). Choose a smooth spatial rotation of two field copies equal to a quarter turn on that shadow and the identity on the exterior of \(I\), constant on each tail. The simultaneous rotation of the Cauchy data \(q,p\) is symplectic. Section 5 and Shale's criterion yield an implementing unitary on \(\mathcal H\otimes\mathcal H\). It carries the first copy of \(\mathcal A(R)\) to the second and fixes the first copy of \(\mathcal A(S^\perp)\). Therefore multiplication identifies
\[
   \mathcal A(R)\vee\mathcal A(S^\perp)
      \simeq \mathcal A(R)\,\bar\otimes\,\mathcal A(S^\perp)
\]
by a normal isomorphism respecting each factor. Both representations are standard. In the original space the vacuum is cyclic and separating for the join by cyclicity on \(R\) and on a double cone in the intervening spacelike gap. On the tensor product take the product vacuum. By uniqueness of the standard form of a von Neumann algebra, the isomorphism is spatial. Pulling back \(B(\mathcal H)\otimes1\) gives the required type-I factor inside \(\mathcal A(S^\perp)'=\mathcal A(S)\).

### Unbounded regions

Let \(R\) be connected, open and causally convex. Its development is the product \(U\times V\) of its two open null projections in \(u=x-t,\ v=x+t\). The two null lines through a point give necessity. Conversely take any inextendible causal curve through the product. On the portion in the product it lies in \(J^+(R)\cup J^-(R)\), by matching a null coordinate. This portion meets both sets. For instance going to the future, \(u\) decreases and \(v\) increases. At the exit either \(u\) tends to the lower endpoint of \(U\) or \(v\) to the upper endpoint of \(V\), possibly infinite. In the former case pick a point of \(R\) with \(v\) below the starting value. Eventually on this portion the curve has \(u\) below that point's \(u\), so is in \(J^+(R)\). In the latter case choose a point with \(u\) above the starting value. The past argument is identical with inequalities reversed. The two causal sets of the open \(R\) are open, so they overlap on the connected portion. Causal convexity makes this overlap a subset of \(R\).

Form \(H_R\) from \(U\times V\) by retaining both lower endpoints if both are finite, and replacing both by \(-\infty\) otherwise. Do the analogous operation on the upper endpoints. We claim
\[
                    \mathcal A(R)=\mathcal A(H_R).
 \tag{6}
\]
The time-slice axiom gives the product first. To see why the extra enlargement is harmless, a vector symplectically orthogonal to the product defines by pairing with causal test solutions a tempered Klein–Gordon distribution \(w\) vanishing on that product. It suffices to show it vanishes on the enlarged region as well, by real symplectic double orthogonality.

Here is the needed continuation statement. If \(w\) vanishes for \(u<a,\ b<v<c\), then it vanishes for \(u<a,\ v<c\). Smooth \(w\) by compact spacetime mollifiers first, shrinking the original window slightly. The smoothed solutions and their derivatives have polynomial growth. It suffices to treat these and take the limit. For \(a'<a\), \(v_0\in(b,c)\), write \(s=a'-u,\ r=v_0-v\). On \(s,r\ge0\) the solution obeys
\[
        w_{sr}=\tfrac14 w,\qquad w(s,0)=0,\quad w(0,r)=g(r).
\]
For \(z>0\) the Laplace transform \(F(z,r)=\int_0^\infty e^{-zs}w(s,r)\,ds\) satisfies \(zF_r-g'=F/4\), so
\[
       \int_0^r e^{-p y}g'(y)\,dy
                   =z e^{-p r}F(z,r),\qquad p=1/(4z).
\]
For each \(r>0\) the right side is \(O((1+p)^N e^{-p r})\) as \(p\to\infty\). This implies \(g'=0\) on \((0,r)\). Indeed push \(g'(y)\,dy\) forward by \(x=e^{-y}\). Its integer moments are \(O((1+n)^N e^{-nr})\). The moment series for its Cauchy transform thus extends analytically across \((e^{-r},1)\), so the density vanishes there by Cauchy inversion. Equivalently the difference of the two boundary values is a constant times the density by the Poisson kernel. It follows that \(F=0\), hence \(w=0\) in the quadrant. Varying \(a',v_0\) proves the statement. Swapping the coordinates or reversing both proves all other required extensions, using finite subwindows when needed. This proves (6).

Each retained finite corner of \(H_R\) lies in \(\overline R\). For the lower corner take points approaching each of the two lower projections separately. Their coordinatewise minimum lies in \(R\), since it is either one of them or on a causal path joining them. Use maxima at the upper corner. Thus if \(\overline R\subset S\) for connected \(S\), the finite boundaries of \(H_S\) have strictly positive margins from \(H_R\). If \(H_S\) is the full plane use \(B(\mathcal H)\) as intermediate factor. Otherwise the diamond and wedge result applies.

For finitely many components group the components of \(R\) lying in each component \(S_j\) of \(S\). Their closures lie in that same component. Inside \(H_{S_j}\) take a diamond or a like-oriented wedge containing the entire group of enlarged regions and leaving positive margins at the finite endpoints. This is possible by finiteness. Use one intermediate type-I factor per nonempty group. These factors commute because distinct components of a causally convex open set are spacelike separated at the level of their local algebras. Their finite join is type I, as seen by successively tensor-decomposing each factor and placing the others in its commutant. This proves the stated split property for the target and both probes. The scalar probe also satisfies it.

## Sources and standard results used

* [MSN] Mandrysch, Simmons and Navascués, *Causality and realizability of local operations in quantum field theory*, arXiv:2607.12976, Secs. II, IV.3, V.3.1 and the Bell-test induction.
* [FV] Fewster and Verch, *Quantum Fields and Local Measurements*, arXiv:1810.06512, Secs. 2–3, in particular Proposition 3.1, and the scalar model of Sec. 4.
* Q. Qian, Physics Commons issue #6743 on PC-007958, 24 December 2026. Prior overlap-rule obstruction.
* The standard vacuum Reeh–Schlieder theorem, Shale's implementability criterion, Araki's CCR commutant theorem and spatial uniqueness of standard forms are used in their usual forms stated in the proof.

