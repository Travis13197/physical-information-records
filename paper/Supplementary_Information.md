# Supplementary information for *Some Thoughts on the Nature of Information: The Observer Is the Creator*

Chuanyang Liu^\*^

National University of Defense Technology, Changsha, China

\* Corresponding author, Chuanyang Liu · [liuchuanyang13@nudt.edu.cn](mailto:liuchuanyang13@nudt.edu.cn)

## S1. One trial and its two scores

Let $U=(U_1,\ldots,U_n)$ be independent fair bits and write $s_j=2U_j-1$. A writer sees the preparation once. It seals a message $M$ with at most $m$ values, or a single qubit. A public seed $R$ is independent of the preparation and available to both readers. All private coins are fresh. The writer is fixed before any query choice. One may evaluate each candidate $j$ separately on the same source ensemble, or draw $J$ independently after sealing. In the latter protocol $J$ is independent of the preparation, the public seed and the private coins used in writing. Each query is evaluated on the same input distribution. One query is used per trial. For a qubit the query and the intended use may determine the measurement. There is no shared entanglement or other input-dependent channel to the reader.

For query $j$ the referee generates a binary event $B$ with probability $q_j(U)=1/2+x_js_j$, where $x_j=v_j/2$ and $0\le v_j\le1$. Conditional on $(U,J)$ the event noise is independent of the writer, the reader and their coins. The reader locks its report $D\in[0,1]$ before seeing $B$. In the sampling task the reader generates a bit $Y$. With **separate readouts**, the sampler and forecaster use the same writer and may use different decoders. With a **common dial**, the number $D$ is the forecast and $Y$ is drawn with bias $D$ using a fresh independent coin. Forecast-only imposes no sampling requirement.

| Quantity | Definition on query $j$ |
|----------------|-----------------------------------------------------|
| Cell error | $\eta=\max_{u,j}\lvert\Pr(Y=1\mid u,j)-q_j(u)\rvert$, the largest binary total variation distance |
| Sampling fidelity | $F=1-\eta$, with seeds and private coins averaged inside each preparation–query cell |
| Brier excess | $L_j=\mathbb E[(D-B)^2\mid j]-\mathbb E[q_j(1-q_j)\mid j]$, with the square evaluated on each trial |
| Worst-query excess | $\rho=\max_j L_j$, in squared probability units |

Write $Z$ for the information actually available to a forecast, including its readout. Fix $j$ and abbreviate $q=q_j(U)$. Conditional independence gives the first identity below. The second follows by projecting $q$ onto functions of $Z$ and $j$.

$$
L_j=\mathbb E[(D-q)^2\mid j],\qquad
\inf_D L_j=\mathbb E[\operatorname{Var}(q\mid Z,j)\mid j].
$$

The optimum is $\mathbb E[q\mid Z,j]$. For a single classical record available on every query, all optimal excesses vanish exactly when $Q(U)=(q_j(U))_j$ is a function of that record almost surely. With finitely many queries one can intersect their probability-one sets. The one-shot, fixed-length, zero-excess message alphabet must distinguish the distinct vectors $Q(u)$ on the support. Sending the vector's class label suffices. Exact sampling of a target channel only asks for a stochastic postprocessing of the record. Equivalence for *all* decisions about the source is the stronger comparison of experiments studied by Blackwell [1].

The optimal logarithmic risk in bits is $H_2(B\mid Z,J=j)$. Adding $U$ reduces it to $H_2(B\mid U,J=j)$. The reduction is $I_2(B{:}U\mid Z,J=j)$. We write $I_2(V{:}W\mid H)$ for conditional mutual information in bits and $h_2$ for the binary entropy. Brier and logarithmic scores elicit the same conditional probability while assigning different costs to losing it [2].

**Table S1. Minimum worst-query Brier excess.** In the last two columns the sampling tolerance is zero. Each column optimizes its own writer. Section S2 gives the classical separate-readout bounds, S3 the common-dial optimization, S5 the qubit bounds and S6 the three-bit classical saturation certificate.

| Visibility vector | Carrier | Forecast only | Separate readouts | Common dial |
|----------------------|---------------|-----------:|---------:|---------:|
| $(4/5,1/5)$ | One bit | $4/425$ | $4/125$ | $1/25$ |
| $(4/5,1/5)$ | One qubit | $4/425$ | $4/425$ | $1/25$ |
| $(1/2,1/2)$ | Either carrier | $1/32$ | $1/32$ | $1/16$ |
| $(1/2,1/2,1/2)$ | One bit | $1/24$ | $3/64$ | $3/16$ |
| $(1/2,1/2,1/2)$ | One qubit | $1/24$ | $1/24$ | $1/8$ |

## S2. Partitions of a finite classical source

For a deterministic writing map $f$ into at most $m$ messages let $T_{fj}=\mathbb E[s_j\mid f(U)]$, $C_j(f)=\mathbb E\lvert T_{fj}\rvert$ and $A_j(f)=\mathbb E T_{fj}^2$. Set $w_j=x_j^2$, $c_j=(v_j-2\eta)_+$, and $t_+=\max(t,0)$. There is a writer with sampling error at most $\eta$ and forecast excess at most $\rho$ on every query exactly when some probabilities $\lambda_f$ on the finite set of partitions satisfy, for every $j$,

$$
\sum_f \lambda_f C_j(f)\ge c_j,\qquad
w_j\left(1-\sum_f \lambda_f A_j(f)\right)\le\rho.
$$

**Proof.** Any stochastic writer can be realized by drawing a deterministic encoding table independently of $U$. Revealing the table to the reader gives a converse because the original reader can ignore it. In this enlarged record the conditional mean of $q_j$ is $1/2+x_jT_{fj}$. Its Bayes excess is the expression on the right of the feasibility test. Given $f(U)$, the largest correlation between $s_j$ and any decoded sign is $C_j(f)$, attained by the sign of $T_{fj}$. Each preparation cell with error at most $\eta$ contributes at least $v_j-2\eta$ to the average signed correlation. This proves necessity for both uses of the same writing table.

For sufficiency, publicly draw $f$ and a uniform sign vector $r$. Write the message for $r\odot s$, where $\odot$ means coordinatewise multiplication. Decode a most likely sign in the masked coordinates and multiply it by $r_j$. For fixed $s$, the vector $t=r\odot s$ is uniform and $r_j=s_jt_j$. The conditional mean of the decoded sign is therefore $s_j\sum_f\lambda_f C_j(f)$ in **every** cell. Independent flips reduce its amplitude to $\min(v_j,\sum_f\lambda_f C_j(f))$. The forecast uses the posterior given the same public table, mask and message. Its second moment averages to $\sum_f\lambda_f A_j(f)$. This realizes both inequalities. The public mask is part of the shared-randomness random access code [3].

Given a cellwise tolerance, the two constraints form a linear program in the same partition weights. Its sampling and forecasting optima can therefore use different mixtures when considered separately.

**One-bit budget.** For a nonconstant binary writer $f\in\{-1,1\}$, let $\mu=\mathbb E f$, $d_j=\mathbb E(s_j f)$ and $p=\Pr(f=1)$. The two conditional sign means are $d_j/(2p)$ and $-d_j/[2(1-p)]$. Thus $C_j=\lvert d_j\rvert$ and $A_j=d_j^2/(1-\mu^2)$. The signs $s_j$ are orthonormal in $L^2$. Bessel's inequality applied to $f-\mu$ gives $\sum_j A_j\le1$. Constant writers have zero moments. Averaging over the public table preserves this budget. For equal visibilities a uniform coordinate lottery attains the forecast-only lower bound $w(1-1/n)$.

For two bits the possible partitions are constant, parity, a coordinate, and one input against the other three. Constant and parity have zero moments. A coordinate has $(C,A)=(1,1)$ for its own query and $(0,0)$ for the other. The one-against-three cut gives $(1/2,1/3)$ on each query. A fair lottery over the two coordinates gives $(1/2,1/2)$ on each and dominates this cut. Hence for both moments one can use coordinate shares $a_j\ge0$, $a_1+a_2\le1$. The lottery writes the selected source bit and uses a constant on any unassigned share. For separate readouts feasibility becomes $a_j\ge c_j$, $w_j(1-a_j)\le\rho$.

At $v=(4/5,1/5)$, forecast-only equalizes the two losses at $a=(16/17,1/17)$. With exact sampling the optimal lottery must allocate $(4/5,1/5)$, giving $\max(4/125,1/125)=4/125$. The ratio $(4/125)/(4/425)=3.4$ compares excesses over full-input risk. With two half-visible coordinates the equal lottery yields absolute risks $8/32$, $7/32$ and $6/32$ for the blind, one-bit and full-input forecasters respectively. Exact sampling leaves the middle risk unchanged.

The forecast-only asymmetric allocation remains feasible until the second share floor reaches $1/17$, at $F=79/85$. In the symmetric half-visible case the lottery also minimizes log excess. Put $K(t)=1-h_2((1+t)/2)$. Its even power series has nonnegative coefficients, so $K(vT)\le T^2 K(v)$ for $\lvert T\rvert\le1$. Since $A_1+A_2\le1$, some query gains at most $K(v)/2$ over the blind log forecast. The equal lottery attains that bound on both queries. Its log excess over the full input is $[1-h_2(3/4)]/2$ bit.

**Finite curves for three to five coordinates.** For equal visibilities, public coordinate permutations realize the averages $\bar C=n^{-1}\sum_j C_j$ and $\bar A=n^{-1}\sum_j A_j$ on every query. For a binary cut of size $k$ out of $N=2^n$ inputs with column sums $b_j$ over the cut, $C_j=2\lvert b_j\rvert/N$ and $A_j=b_j^2/[k(N-k)]$ for $0<k<N$. Applying these expressions to all cuts gives $\bar C+2\bar A\le1$ for $n=3$, $\bar C+2\bar A\le3/4$ for $n=4$, and $19\bar C+56\bar A\le15$ for $n=5$. The respective checks use 128 and 32,768 unlabelled binary partitions at dimensions three and four, and 7,581 monotone Boolean functions at dimension five. The last enumeration suffices because one may first orient every $b_j$ nonnegative. Sorting membership along an axis moves a lone occupied vertex to the plus side, retains $k$ and the other columns, and increases or preserves that axis sum. Successive sorts preserve monotonicity on the previously sorted axes. Mixtures of a coordinate and a forecast-optimal saturating writer in S6 meet each supporting line up to $\bar C=c_n$. The coordinate endpoint gives $\bar A=1/n$, the largest possible value.

For three inputs and three messages, enumerate set partitions by adding each input to an existing cell or opening the next one until the three-cell limit. The 1,094 partitions give $\bar A\le1/2$, $\bar C\le7/12$ and $3\bar A+\bar C\le2$. The two relevant vertices $(\bar C,\bar A)=(1/2,1/2),(7/12,17/36)$ are attained respectively by the cells $\{000,001,010,011\},\{100,101\},\{110,111\}$ and $\{000,001,010\},\{011,101,111\},\{100,110\}$ after public permutation and masking. With four messages the same enumeration of 2,795 partitions gives $\bar C,\bar A\le2/3$, attained by storing two random coordinates. These caps give maximal fidelities $9/10,113/120,59/60$ for two, three and four messages at $v=0.7$.

**Four signs and three messages.** For the symmetric separate-readout problem the same recurrence scans 7,174,454 unlabelled partitions into at most three cells. The tight supports are $\bar C\le1/2$, $\bar A\le3/8$ and $664\bar C+2240\bar A\le1089$. The upper frontier joins $(3/8,3/8)$ to $(1/2,757/2240)$. One writer attaining the first endpoint has cell masks $000F$, $F0F0$ and $0F00$ in hexadecimal, with bit $u$ indexing the four-bit integer $u$ from 0 through 15. For the second endpoint the masks are $007F$, $E880$ and $1700$. Public permutation and sign masks symmetrise each writer, and a public lottery attains the intervening segment. A separate exhaustive check chooses the cell containing input zero, then the cell containing the smallest remaining input, and assigns the rest to the last cell. Integer support tests suffice in both enumerations. At $v=1/2$ the optimal forecast-only and exact-sampling separate-readout excesses are $5/128$ and $1483/35840$. This calculation uses three messages. The four-sign saturation in S6 uses two.

Independence of the query matters even when every preparation–query cell occurs. For two half-visible bits take $\Pr(J=1\mid s)=1/2+(s_1-s_2)/5$. Then $\mathbb E[s_j\mid J=j]=2/5$. The fair lottery still samples every cell exactly. On a hit, forecast $q_j$. On a miss, the constant $3/5$ already gives excess $(1/2)(1/4)^2[1-(2/5)^2]=21/800<1/32$. Here the query label carries preparation information.

## S3. One displayed probability for sampling and forecasting

Fix a query and write $x=v/2$. Let $H$ contain the complete classical readout, including any randomness used to choose the display, so $D$ is a function of $H$. Put $T=\mathbb E[s_j\mid H,j]$, $a=\mathbb E T^2$ and $P=D-1/2$. The orthogonal projection identity and the worst-cell sampling constraint give

$$
L=x^2(1-a)+\mathbb E(P-xT)^2,\qquad
\mathbb E(PT)=\mathbb E(Ps_j)\ge x-\eta.
$$

Thus $\mathbb E[(P-xT)T]\ge x(1-a)-\eta$. By Cauchy–Schwarz,

$$
L\ge h(v,a,\eta)=x^2(1-a)+\frac{[x(1-a)-\eta]_+^2}{a}.
$$

For $a=0$ the query is feasible only for $\eta\ge x$, when $h=x^2$. The function is nonincreasing in $a$. Where the positive part is active it is $(x-\eta)^2/a-x^2+2x\eta$. On the other branch it is $x^2(1-a)$. A bound on the recoverable second moment can therefore replace the actual $a$ in this lower bound.

For two classical coordinates use the shares from S2. On a hit, display $1/2+s_j k_j$ with $k_j=\max(x_j,(x_j-\eta)/a_j)$. On a miss display $1/2$. The constraint $a_j\ge c_j$ ensures $k_j\le1/2$. A zero share uses only the miss rule. The conditional mean displacement is $s_ja_j k_j$ on every preparation. Substitution gives $L_j=h(v_j,a_j,\eta)$. For a single qubit with at most three coordinates S5 gives the corresponding construction with $a_j\ge c_j^2$. In these respective cases the exact common-dial minimax problem is

$$
\min_{\substack{a_j\ge d_j\\\sum_j a_j\le1}}\ \max_j h(v_j,a_j,\eta),\qquad
d_j=c_j\ \text{(two classical coordinates)},\quad d_j=c_j^2\ \text{(up to three qubit axes)}.
$$

**Primal and dual witnesses at $1/25$.** With $\eta=0$ and positive $v_j$, the component loss is $w_j(1/a_j-1)$. For two coordinates with $v_1+v_2\le1$, equalizing the losses gives $a_j^*=v_j/(v_1+v_2)$, admissible for both carriers, and $t^*=v_1v_2/4$. For an explicit dual certificate set $K=(v_1+v_2)^2/4$. Every tangent at $a_j^*$ has slope $-w_j/(a_j^*)^2=-K$. The epigraph multipliers for the two component inequalities are $1/2,1/2$, the multiplier for $a_1+a_2\le1$ is $K/2$ and the share-floor multipliers are zero. Indeed convexity gives

$$
\max_j h(v_j,a_j,0)\ge \tfrac12\sum_{j=1}^2 h(v_j,a_j,0)
\ge t^*+\tfrac K2(1-a_1-a_2)\ge t^*.
$$

For $(4/5,1/5)$ these multipliers are $(1/2,1/2,1/8)$ and $a^*=(4/5,1/5)$. The classical hit displays are $0,1$ and the miss display is $1/2$. The qubit uses orthogonal components $s_j\sqrt{a_j^*}$ and displays $1/2+z\sqrt{a_j^*}/2$ for the measured sign $z$. Both writers reproduce every cell probability and both queries have excess $1/25$. The separate-readout qubit in Table S1 uses a different allocation.

The same lower bound has a certificate on the original eight preparation–query cells. Weight each forecast loss by $1/2$, and give the cell equality $q_j(s)-\mathbb E[D\mid s,j]=0$ the signed multiplier $y_{sj}=(1-v_j)s_j/8$. Thus $y_{s1}=s_1/40$ and $y_{s2}=s_2/10$. For each query write $P_j=D-1/2$, $T_j=\mathbb E[s_j\mid H,j]$ and $A_j=\mathbb E T_j^2$. Completing the square gives

$$
\frac12\sum_j L_j+\sum_{s,j}y_{sj}\bigl(q_j(s)-\mathbb E[D\mid s,j]\bigr)
=\frac12\sum_j\left[\mathbb E(P_j-T_j/2)^2+x_j-x_j^2-A_j/4\right].
$$

The right side is at least $(x_1-x_1^2+x_2-x_2^2)/2-1/8=1/25$, by the one-bit or one-qubit budget. Exact sampling makes the equality terms on the left vanish. Both stated writers set $P_j=T_j/2$ and exhaust the budget. This supplies a dual lower bound before reducing the problem to shares.

For equal visibilities one share is at most $1/n$. When equal shares are admissible and attainable, the value is $h(v,1/n,\eta)$. This gives $1/16$ for two half-visible coordinates and $1/8$ for three half-visible qubit coordinates at $\eta=0$. For two half-visible classical coordinates the full curve is $1/32+2(1/8-\eta)_+^2$. Three half-visible classical coordinates need the majority construction of S6 at zero error.

**A single query.** Consider three equiprobable preparations with probabilities $q\in\{0,b,1\}$, $0<b\le1/2$, and a one-bit message. Forecast-only merges the closest pair, $0,b$, which contributes $b^2/6$. To sample exactly, each positive-weight encoding table must send the two endpoints to different messages. Since their output laws are point masses, both messages have deterministic sampling decoders. In the public-table representation the middle point joins the endpoint 1 with probability $b$. The two merging costs for Bayes forecasting are $(1-b)^2/6$ and $b^2/6$, respectively. Their weighted mean is $b(1-b)/6$. If the two uses share a display, the endpoint laws force it to be $0$ or $1$ on every message. The middle cell then has squared error $b(1-b)$ with source weight $1/3$. Assigning the middle input to the two endpoints with the stated public weights attains all sampling bounds. For $b=1/4$ the three optima are **$1/96$, $1/32$ and $1/16$**. With only two preparations a one-bit writer can send their identity.

**Arbitrary finite preparation sets.** For a finite source with full-support prior $\pi(u)$ and given $q_j(u)$, one can also optimize the common dial directly, allowing continuous reports. Enumerate partitions $f$ into at most $m$ cells, let $z_{fkj}=\lambda_f D_{fkj}$ for cell $k$, and minimize $t$ subject to $\sum_f\lambda_f=1$, $0\le z_{fkj}\le\lambda_f$ and

$$
\left\lvert\sum_f z_{f,f(u),j}-q_j(u)\right\rvert\le\eta,\qquad
\sum_{f,u}\pi(u)\frac{(z_{f,f(u),j}-\lambda_f q_j(u))^2}{\lambda_f}\le t.
$$

At zero weight the corresponding term is zero. A public encoding table realizes the chosen mixture. Conditional on the table and cell, taking the mean of an additional randomized report preserves the sampling law and lowers its mean squared loss by Jensen's inequality. This proves the program for the two scores above. Adding calibration constrains the distribution of displays as well as their means.

## S4. Calibration by preparation and by display

For each fixed query group the same locked displays in two ways. The preparation groups determine $\mathbb E[D\mid U,j]$. The display groups determine $\mathbb E[B\mid D,j]$, using the referee's actual events. The population reliability tolerance is

$$
\delta_j=\operatorname*{ess\,sup}_{D\sim P_{D\mid J=j}}
\left\lvert\mathbb E[B\mid D,J=j]-D\right\rvert.
$$

The display may take any real value in the unit interval, with atoms allowed. The tolerance uses its law with the seed averaged out. Requiring an atomless law would define another optimisation problem. For a finite alphabet it is the maximum over occupied values. For a continuous display, finite prespecified bins measure the *mean residual* $\mathbb E[B-D\mid D\in I,j]$ on each occupied bin $I$. Cancellation inside a bin can hide a nonzero essential supremum. Conditioning additionally on $R$ imposes a different test, just as seed-resolved sampling would.

**Exact identification.** Exact sampling gives $\mathbb E[D\mid U,j]=q$. With independent event noise, exact reliability gives $\mathbb E[q\mid D,j]=D$. Multiply the first identity by $q$ and the second by $D$ and average. Then $\mathbb E(qD)=\mathbb E q^2=\mathbb E D^2$, hence $D=q$ almost surely. Conversely this display passes both tests. Bickel and Mallows treat precisely the two reverse conditional means. Bickel and Blackwell's earlier decision-theoretic result concerns unbiased Bayes estimators and zero Bayes risk under its loss and regularity conditions. Here the bounded probabilities permit the square-integrable proof above [4,5].

**Two-bit tolerance.** Set $b_j=\min(1/2,x_j+\delta_j)$. The true posterior event probability lies in $[1/2-x_j,1/2+x_j]$, so reliability implies $\lvert D-1/2\rvert\le b_j$ almost surely. Cell error $\eta_j$ demands $(x_j-\eta_j)_+\le b_j C_j$, where $C_j$ is the available first absolute moment. S2 gives $C_1+C_2\le1$. Conversely, take a lottery with $a_j\ge(x_j-\eta_j)_+/b_j$ and the hit display from S3. A nonzero hit displacement is at most $b_j$, and its reliability residual is the displacement minus $x_j$. The miss residual vanishes. Thus the exact feasibility test is

$$
\sum_{j=1}^2\frac{(x_j-\eta_j)_+}{b_j}\le1,
$$

with $0/0=0$. In the sampling-feasible region the symmetric threshold is $\delta_{\min}=(v/2-2\eta)_+$. For $v=1/2$, at $\eta=0,1/16,1/8$ it is respectively $1/4,1/8,0$. For instance, a fair coordinate lottery can report uniformly in $[0.09,0.11]$, $[0.49,0.51]$ or $[0.89,0.91]$ for a negative hit, a miss or a positive hit. Its cell error is $0.05$. It has no point masses, yet its essential-supremum residual is $0.16$.

**Event leakage and a paired check.** At fixed $j$, write $e(D)=D-\mathbb E[B\mid D]$, $b(U)=\mathbb E[D\mid U]-q$. For any constant $d_0$, expanding the products gives

$$
\mathbb E(D-q)^2=\mathbb E[(D-d_0)e(D)]-\mathbb E[(q-d_0)b(U)]+\mathbb E[\operatorname{Cov}(D,B\mid U)].
$$

The covariance vanishes under the independent-event protocol. If $q=1/2$ and the event coin leaks to the reader, $D=B$ passes both population tests but $\mathbb E(D-q)^2=1/4$. A direct experimental check uses two external events $B_1,B_2$ with $\mathbb E[B_i\mid U,J=j,D]=q_j(U)$ for $i=1,2$. The referees generate the events independently conditional on $(U,J=j,D)$. The expected value of $(D-B_1)(D-B_2)$ is then $L_j$. Copying $B_2=B_1$ adds $\mathbb E[q(1-q)\mid j]$, which is $3/16$ at half visibility. These comparisons require a common preparation and a locked display for the two referees.

## S5. A single qubit as the only transmitted system

Fix a seed and write the encoded state as $\rho_s=(I+\boldsymbol r_s\cdot\boldsymbol\sigma)/2$, where $\lVert\boldsymbol r_s\rVert\le1$ and $\boldsymbol\sigma=(X,Y,Z)$ are the Pauli operators. Put $\boldsymbol\mu=\mathbb E\boldsymbol r_s$, $\boldsymbol b_j=\mathbb E(s_j\boldsymbol r_s)$, $\bar\rho=\mathbb E\rho_s$ and $\Delta_j=\mathbb E(s_j\rho_s)=\boldsymbol b_j\cdot\boldsymbol\sigma/2$. For any positive operator-valued measure (POVM) $(E_\ell)$ the probability of outcome $\ell$ is $p_\ell=\operatorname{Tr}(E_\ell\bar\rho)$, and its posterior sign mean is $\operatorname{Tr}(E_\ell\Delta_j)/p_\ell$ on occupied outcomes.

**A budget shared by all readouts.** For $\lVert\boldsymbol\mu\rVert<1$, solve the symmetric logarithmic derivative (SLD) equation $2\Delta_j=\bar\rho \Lambda_j+\Lambda_j\bar\rho$. The Pauli anticommutator gives

$$
\Lambda_j=\boldsymbol l_j\cdot\boldsymbol\sigma-(\boldsymbol\mu\cdot\boldsymbol l_j)I,\qquad
\boldsymbol l_j=(I-\boldsymbol\mu\boldsymbol\mu^{\mathsf T})^{-1}\boldsymbol b_j.
$$

The trace $\operatorname{Tr}(E_\ell\Delta_j)$ is the real part of $\operatorname{Tr}(E_\ell \Lambda_j\bar\rho)$. Apply Hilbert–Schmidt Cauchy–Schwarz to $E_\ell^{1/2}\bar\rho^{1/2}$ and $E_\ell^{1/2} \Lambda_j\bar\rho^{1/2}$. After division by $p_\ell$ and summation, the second posterior moment obeys

$$
\sum_{\ell:p_\ell>0}\frac{(\operatorname{Tr}E_\ell\Delta_j)^2}{p_\ell}
\le\operatorname{Tr}(\bar\rho \Lambda_j^2)=\boldsymbol b_j^{\mathsf T}(I-\boldsymbol\mu\boldsymbol\mu^{\mathsf T})^{-1}\boldsymbol b_j=:a_j^{(R)}.
$$

Measuring the spectral projections of $\Lambda_j$ gives equality, since the posterior sign mean then equals the measured eigenvalue on each occupied eigenspace. The inverse matrix has largest eigenvalue $1/(1-\lVert\boldsymbol\mu\rVert^2)$. Componentwise Bessel gives $\sum_j\lVert\boldsymbol b_j\rVert^2\le\mathbb E\lVert\boldsymbol r_s\rVert^2-\lVert\boldsymbol\mu\rVert^2\le1-\lVert\boldsymbol\mu\rVert^2$. If the mean state is pure, all the states in that ensemble are identical and every budget is zero. Hence $a_j=\mathbb E_R a_j^{(R)}$ satisfies $\sum_j a_j\le1$ for any number of coordinates. The argument bounds even a different POVM for each query and purpose. The SLD inequality has its origin in quantum estimation, and Bayesian quantum estimation also optimizes a quadratic cost [6,7,8].

By Cauchy–Schwarz a sampled sign can have correlation at most $\sqrt{a_j}$ with the queried input sign. Thus $a_j\ge c_j^2$. Separate-readout forecasts have $L_j\ge w_j(1-a_j)$, while S3 gives $L_j\ge h(v_j,a_j,\eta)$ for the common dial. For $n\le3$, use orthogonal Pauli axes $P_j$ and write

$$
\rho_s=\tfrac12\left(I+\sum_j s_j\sqrt{a_j}\,P_j\right).
$$

Its Bloch vector has squared length $\sum_j a_j\le1$. Measuring $P_j$ gives sign $z$ with $\mathbb E[z\mid s,j]=s_j\sqrt{a_j}$ and $T=z\sqrt{a_j}$. For separate uses, attenuate the sample by independent flips to amplitude $\min(v_j,\sqrt{a_j})$ and forecast $1/2+x_j z\sqrt{a_j}$ from the sharp outcome. For a common dial, use one report

$$
D=\tfrac12+z\max\!\left(x_j\sqrt{a_j},\frac{x_j-\eta}{\sqrt{a_j}}\right).
$$

Use $D=1/2$ at zero share. The share floor keeps the report in $[0,1]$. Its conditional mean in every cell meets the sampling constraint and direct substitution attains $h$. This establishes both minimax formulations through three coordinates. In Table S1 the asymmetric separate allocation $(16/17,1/17)$ meets both squared share floors. From S2 the best classical separate value at that point is $4/125>4/425$. At the half visibility in Table S1, $a_j=1/n$ attains all three qubit entries for both two and three coordinates.

**Sharp and attenuated outcomes.** For the two-coordinate square code at $v=1/2$, the sharp sign has amplitude $1/\sqrt2$ and raw fidelity $(5-\sqrt2)/4$. Flipping it with probability $(1-1/\sqrt2)/2$ gives $F=1$. The unflipped sign gives forecast excess $1/32$. If only the flipped sign survives, its posterior sign mean has magnitude $1/2$ and the excess is $3/64$. In the separate protocol the square code and the classical equal lottery tie at $1/32$. Their probabilities of guessing the actual event correctly are $(1+v\mathbb E\lvert T\rvert)/2$, respectively $0.676777$ and $0.625$. Their log excesses are $0.09657418$ and $0.09436094$ bit, obtained by subtracting $h_2(3/4)$ from $\mathbb E h_2((1+vT)/2)$. These comparisons use each writer's retained forecast outcome.

**Restricted probability displays.** Suppose both queries are half visible and every report lies in $[\epsilon,1-\epsilon]$, where $0\le\epsilon\le1/2$. With one classical bit the least possible worst-cell sampling error is $\epsilon/2$. Indeed $|2D-1|\le1-2\epsilon$, and S2 gives some query with $C_j\le1/2$. Its mean decoded-sign correlation is at most $(1-2\epsilon)/2$, while cell error $\eta$ requires at least $1/2-2\eta$. Equal coordinate selection attains equality by displaying the permitted endpoint on a hit and $1/2$ on a miss. For a qubit, the square code can instead display $1/2\pm1/(2\sqrt2)$ on its sharp outcomes. Their conditional mean is $q_j(u)$ in every cell, so at $\epsilon=0.1$ it has zero cell error while the classical minimum is $0.05$. Thus even carriers with the same unrestricted optimal common-dial Brier score can require different probability scales.

**Depolarization of the asymmetric code.** If the stored Bloch vector is multiplied by $0\le\gamma\le1$, the fixed allocation $(16/17,1/17)$ yields outgoing budgets $\gamma^2(16/17,1/17)$. Separate exact sampling requires $\gamma\ge\sqrt{17}/5$. Its forecast beats the classical excess $4/125$ when $\gamma>\sqrt{17/20}$. Reoptimizing the writer at known $\gamma$ changes the latter threshold. Indeed the SLD bound on outgoing states gives a total budget at most $\gamma^2(1-\lVert\boldsymbol\mu\rVert^2)/(1-\gamma^2\lVert\boldsymbol\mu\rVert^2)\le\gamma^2$ for each seed, where $\boldsymbol\mu$ is the incoming mean. A pure incoming mean encodes no information. Two orthogonal axes can attain any outgoing allocation with sum at most $\gamma^2$. The second query needs $a_2\ge1/25$ for exact sampling and the first needs $a_1>4/5$ to beat $4/125$. Conversely $a_2=1/25$ and $a_1=\gamma^2-1/25$ satisfy both goals when $\gamma>\sqrt{21}/5$. This is a separate-readout test on the asymmetric writer.

**A necessary bound in finite dimension.** Fix the public seed and restrict the transmitted system to the support of its mean state $\bar\rho$, of rank $k$ with eigenvalues $p_1,\ldots,p_k>0$. Put $\Delta_j=\mathbb E[s_j\rho_s]$. The symmetric operator equation above and its spectral measurement give the largest posterior second moment for each query,

$$
a_j^*=\sum_{a,b=1}^k\frac{2|(\Delta_j)_{ab}|^2}{p_a+p_b}.
$$

Apply Bessel's inequality to each matrix entry of $\rho_s-\bar\rho$ in this basis. The coordinate signs are orthonormal and have zero mean. Using $2/(p_a+p_b)\le (1/p_a+1/p_b)/2$ and hermiticity gives

$$
\sum_j a_j^*\le \sum_{a,b}\frac{2\mathbb E|(\rho_s)_{ab}|^2}{p_a+p_b}-1
\le \operatorname{Tr}\!\left[\bar\rho^{-1}\mathbb E(\rho_s^2)\right]-1\le k-1.
$$

The subtracted term is $\sum_a p_a=1$. The last inequality follows from $\rho_s^2\le\rho_s$. Averaging over seeds bounds the total by the mean support rank minus one, and hence by the transmitted dimension minus one. This is a necessary resource bound. The orthogonal-axis constructions above establish attainability in the named qubit cases.

**Four queries at $v=1/2$.** For $n\ge4$ the share inequalities are necessary. At four coordinates the share test admits $a_j=1/4$ and $F=1$, a point excluded by the converse below. The following construction and converse give an interval for the actual maximum. Use the four read axes $(X,X,Y,Z)$ with unit vectors $\boldsymbol d_i$, and encode along $\sum_i s_i\boldsymbol d_i$ normalized to unit length. Publicly permute the coordinates and use the reversible input mask of S2. For the two repeated-axis roles the sharp correlations are $u=1/\sqrt6$. For the other two roles they are $t=(1/\sqrt6+1/\sqrt2)/2$. This average is over the two equally likely cases of agreeing and opposing repeated signs. Sign inversion of the entire input makes the mean state maximally mixed. The posterior sign magnitudes for the four roles are therefore $u,u,t,t$. The mask makes the cellwise amplitude $c=(u+t)/2=(\sqrt6+\sqrt2)/8$ uniform. The forecaster knows the permutation and retains $A=(u^2+t^2)/2$. The achieved separate point is $F=3/4+c/2\simeq0.99148146$ and $\rho=(1-A)/16\simeq0.04757278$. Its hard sign readout is the four-bit construction of Ambainis and colleagues [3].

For the converse every binary decoded qubit observable has sign mean $b_j+\boldsymbol d_j\cdot\boldsymbol r_s$ with $\lVert\boldsymbol d_j\rVert\le1$. The offsets drop out against fair signs. The mean correlation over four queries is at most $\mathbb EW/4$, where $W=\lVert\sum_j s_j\boldsymbol d_j\rVert$. Separate convexity of $\mathbb E W$ allows the maximum over the unit balls to be taken on four unit spheres. Then $\mathbb EW^2=4$ and orthogonality of distinct sign-pair products gives

$$
\operatorname{Var}(W^2)=4\sum_{i<j}(\boldsymbol d_i\cdot\boldsymbol d_j)^2\ge8/3.
$$

Indeed $S=\sum_j\boldsymbol d_j\boldsymbol d_j^{\mathsf T}$ has $\operatorname{Tr}S^2\ge(\operatorname{Tr}S)^2/3=16/3$. Also $W\le4$, so $\operatorname{Var}(W^2)\le36\mathbb E(W-2)^2=144(2-\mathbb EW)$. Thus the mean correlation is at most $107/216$, seed mixtures included. Each cell has correlation at least $1/2-2\eta$ if the target is met to tolerance $\eta$. Together the bounds give

$$
\tfrac34+\frac{\sqrt6+\sqrt2}{16}\ \le F_{\max}\le\frac{431}{432}\simeq0.99768519.
$$

The lower endpoint includes the forecast cost above. The upper endpoint bounds sampling alone. For a classical bit the maximal common hard amplitude at four coordinates is $3/8$ (S6), giving $F_{\max}=15/16$ for this target. Suzuki's rigidity theorem fixes a strategy attaining optimal average hard-readout bias in an $(n,n-1)$ quantum random access code of dimension at most $2^{n-1}$ up to a single label-preserving unitary. Its $n=2$ case bears on the optimal two-to-one hard-decision code. The four-to-one interval here has dimension two, and the asymmetric objective also scores a forecast and cellwise simulation. Those hypotheses and objectives give distinct optimization problems [9].

## S6. Saturation of the finite one-bit sampling bound

For equal visibilities define $c_n=\mathbb E\lvert\sum_j s_j\rvert/n$. For every binary writer the formula $C_j=\lvert\mathbb E(s_j f)\rvert$ from S2 gives

$$
\sum_j C_j=\max_{\xi_j\in\{-1,1\}}\mathbb E\!\left[f(s)\sum_j\xi_js_j\right]\le n c_n.
$$

Choose signs aligning the correlations. Equality requires $f(s)=\operatorname{sgn}(\sum_j\xi_j s_j)$ at every input where the sum is nonzero. At exact sampling with $v=c_n$ every query requires average correlation at least $c_n$. Consequently every positive-weight public table saturates the sum and every query exhausts its available mean absolute posterior. This is the extremal majority argument for a one-bit random access code [3].

**Odd $n\ge3$.** There are no ties. Every saturating writer is a signed majority, up to relabelling the message. It is balanced. By symmetry its correlation with each aligned sign equals $c_n$, the probability that the other $n-1$ signs tie, namely $\binom{n-1}{(n-1)/2}/2^{n-1}$. Hence $\lvert T_j\rvert=c_n$ and $A_j=c_n^2$. For the common dial set $Z_D=2D-1$. Saturation forces $\mathbb E(Z_D T_j)=\mathbb E\lvert T_j\rvert$, so $Z_D=\operatorname{sgn}T_j$ almost surely. A public mask makes the majority decoder exact in every preparation cell. The separate forecast uses the posterior. With $v=c_n$ these choices give

$$
\rho_{\mathrm{separate}}=\frac{c_n^2(1-c_n^2)}4,\qquad
\rho_{\mathrm{common}}=\frac{1-c_n^2}4,\qquad
\frac{\rho_{\mathrm{common}}}{\rho_{\mathrm{separate}}}=\frac1{c_n^2}\sim\frac{\pi n}{2}.
$$

For $n=3$ the pair is $(3/64,3/16)$ and for $n=5$ it is $(495/16384,55/256)$. The forecast-only value is $c_n^2(1-1/n)/4$ by S2. Both the dimension and the target visibility vary in the displayed asymptotic ratio. At the exact-sampling endpoint a forced report of zero or one assigns zero probability to an event of positive conditional probability. The resulting expected logarithmic loss is infinite. Clipping both endpoints to $\epsilon,1-\epsilon$ with $0<\epsilon<1/2$ gives a finite-loss construction at cell error $\epsilon c_n$.

**Even $n\ge2$ at saturation.** Put $c=\binom n{n/2}/2^n$. Counting a single coordinate in a fair signed majority, or summing the binomial tails, gives $\mathbb E|\sum_i s_i|/n=c$. Sign alignment forces majority away from the ties. The tie slice has probability $c$. Write $h\in\{-1,1\}$ for the rule there, $a=\mathbb E[h\mid\mathrm{tie}]$ and $d_i=\mathbb E[h s_i\mid\mathrm{tie}]$. The off-tie contribution to $\mathbb E(s_i f)$ equals $c$ by permutation symmetry and the definition of $c$. Thus $\mu=ca$, $b_i=c(1+d_i)$ and $\sum_i d_i=0$. On the tie slice each sign has mean zero, variance one and pair covariance $-1/(n-1)$. For any unit vector $u$ orthogonal to the all-ones vector, Cauchy–Schwarz gives $(u\cdot d)^2\le(1-a^2)n/(n-1)$. In particular $\sum_i d_i^2\le n(1-a^2)/(n-1)$. For the recoverable second moment this gives

$$
\bar A=\frac{c^2(n+\sum_i d_i^2)}{n(1-c^2a^2)}\le\frac{n c^2}{n-1}.
$$

Here $nc^2\le1$ follows by squaring $\mathbb E|\sum_i s_i|\le\sqrt n$. If $b_i=0$, the tie rule must be $h=-s_i$ at every tie. At most one coordinate can satisfy this, because two distinct signs differ on a positive fraction of the slice. For every other coordinate both message cells have a nonzero posterior, and saturation forces a common dial to an endpoint. Hence its mean squared sign is at least $(n-1)/n$, averaged over the queries. Both bounds are achieved by uniformly omitting one coordinate and taking the majority of the remaining odd number, with public masking. On the selected coordinates the posterior magnitudes are $nc/(n-1)$, and on the omitted coordinate the posterior mean is zero. The average hard amplitude is $c$. At common visibility $v=c$, therefore,

$$
\rho_{\mathrm{separate}}=\frac{c^2}{4}\left(1-\frac{nc^2}{n-1}\right),\qquad
\rho_{\mathrm{common}}=\frac{(n-1)/n-c^2}{4}.
$$

For two coordinates these values are $1/32$ and $1/16$. For four they reproduce the following tie-by-tie certificate. The result concerns exact sampling at the dimension-dependent saturation point.

**Four coordinates and six ties.** Now $c_4=3/8$. After sign alignment the writer is the ordinary majority off the six tie vertices. Index a tie by the two positions of its plus signs, or equivalently by an edge of the complete graph on four vertices. Let $k$ of those edges be assigned message $+1$ and let $d_i$ be their degrees. The remaining tie signs are $-1$. Counting the inputs gives

$$
\mu=\mathbb Ef=(k-3)/8,\qquad b_i=\mathbb E(s_i f)=(3+2d_i-k)/8,\qquad
\bar A=\frac{\sum_i b_i^2}{4(1-\mu^2)}.
$$

Replacing $f(s)$ by $-f(-s)$ preserves each $b_i$ and exchanges $k$ and $6-k$. The following certificate covers all $2^6$ tie assignments. Degree sequences are listed in descending order. For $k=2$ the two edges meet or are disjoint. With three edges the graph is a star, a path or a triangle.

**Table S2. Four-bit tie-layer certificate.**

| Smaller tie count $k$ | Degree sequences | Largest $\bar A$ | Fewest nonzero $b_i$ |
|-----------:|------------------------------|------------:|---------------:|
| 0 | $(0,0,0,0)$ | $9/55$ | 4 |
| 1 | $(1,1,0,0)$ | $1/6$ | 4 |
| 2 | $(2,1,1,0)$, $(1,1,1,1)$ | $11/63$ | 4 |
| 3 | $(3,1,1,1)$, $(2,2,1,1)$, $(2,2,2,0)$ | $3/16$ | 3 |

For separate readouts the worst risk is at least the mean query risk, hence at least $v^2(1-3/16)/4$. For a common dial the saturation equality forces $Z_D=\operatorname{sgn}T_i$ wherever $T_i\ne0$. Given a binary table, when $b_i\ne0$ this holds on both message cells. Thus the mean over queries of $\mathbb E Z_D^2$ is at least $3/4$. Exact simulation gives $\mathbb E(Z_Ds_i)=v$ for each query, hence its common-dial loss is $(\mathbb E Z_D^2-v^2)/4$.

The triangle assignment implements majority on three coordinates, ignoring the fourth. It has $b=(1/2,1/2,1/2,0)$ up to permutation and attains both bounds. Choose the omitted coordinate uniformly, mask all signs publicly and undo the requested mask after reading. A selected query has hard amplitude $1/2$ and an omitted query has amplitude zero, giving $3/8$ in every cell. The separate forecast reports $1/2+(v/2)T_i$. The common dial reports the appropriate endpoint on a selected coordinate and $1/2$ on the omitted one. The exact four-coordinate saturation costs are

$$
\rho_{\mathrm{separate}}=117/4096,\qquad \rho_{\mathrm{common}}=39/256.
$$

A constant assignment on the entire tie layer also saturates the sampling bound, yet its $\bar A=9/55$ is smaller and all four queries force endpoints. The table shows where the freedom to choose a tie changes each score.

## S7. Symmetric classical block coding for one requested marginal

A writer observes all $L$ independent fair signs before sending one of at most $\lfloor 2^{Lr}\rfloor$ messages. The rate $0\le r\le1$ is in bits per input sign. Independent public randomness is unrestricted. A single fixed or independent query asks for one coordinate. Every full input and every coordinate must obey the same binary *marginal* sampling tolerance $\eta$. Brier loss averages over the source and randomness on each query and is then maximized over coordinates. The closure below allows $L\to\infty$ and limits of achieved tolerances and risks. An online encoder, a jointly prescribed product output on all coordinates, or a further reliability constraint defines a different region.

Let $d=h_2^{-1}(1-r)\in[0,1/2]$, $c=1-2d$ and $x=v/2$. In this closure feasibility requires $\eta\ge(v-c)_+/2$. Throughout the feasible region the minima are

$$
\rho_{\mathrm{separate}}^{\infty}=x^2(1-c^2)=v^2d(1-d),\qquad
\rho_{\mathrm{common}}^{\infty}=h(v,c^2,\eta).
$$

**Converse from the stored record.** Let $I$ be an independent uniform index, $Z=(M,R)$ and $T=\mathbb E[s_I\mid I,Z]$. Source independence, conditional entropy subadditivity and the message alphabet imply

$$
1-r\le\frac1L H_2(U^L\mid Z)\le\mathbb E h_2((1+T)/2).
$$

Here $U^L$ is the binary source word and $I_2(U^L{:}Z)\le H_2(M\mid R)\le Lr$. The function $y\mapsto h_2((1+\sqrt y)/2)$ is decreasing and concave on $[0,1]$. Its complement has the series $\sum_{k\ge1}y^k/[(2k)(2k-1)\ln2]$. Jensen gives $\mathbb ET^2\le c^2$, hence $\mathbb E\lvert T\rvert\le c$. This bounds the sampling amplitude and the separate forecast. Applying S3 to the uniform query bounds the common-dial risk, since the worst query costs at least its average. Independent decoder coins leave $T$ unchanged.

**A second converse from the displayed number.** Discard the message and consider only $(I,D)$. Write $P=D-1/2$, $k=(\mathbb EP^2)^{1/2}$, $u=\mathbb E(s_IP)$. Data processing and source independence give $I_2(s_I{:}I,D)\le L^{-1}\sum_i I_2(s_i{:}Z)\le r$. For a real tilt $\theta$, compare the conditional sign law given $(I,D)$ with the tilted fair law proportional to $\exp(\theta s_I P)$. Nonnegativity of their Kullback–Leibler divergence and averaging over $(I,D)$ give

$$
r\ln2\ge I_2(s_I{:}I,D)\ln2\ge\theta u-\mathbb E\ln\cosh(\theta P)\ge\theta u-\ln\cosh(\theta k).
$$

The last inequality holds because $y\mapsto\ln\cosh(\theta\sqrt y)$ is concave for $y\ge0$. Its derivative is proportional to $\tanh z/z$ with $z=\theta\sqrt y$, a decreasing function. Choose the sign of the tilt to match $u$ and maximize over its magnitude. For $k>0$ its optimal magnitude satisfies $\tanh(\lvert\theta\rvert k)=\lvert u\rvert/k$, with endpoint limits. This gives $r\ge1-h_2((1+\lvert u\rvert/k)/2)$. For $k=0$ we have $u=0$ directly. Thus $u\le ck$, while the cell error enforces $u\ge x-\eta$. For $c>0$, minimizing $k^2-2xck+x^2$ over $(x-\eta)_+/c\le k\le1/2$ gives $k^*=\max(xc,(x-\eta)/c)$ and exactly $h(v,c^2,\eta)$. This calculation uses the second moment of the *display*, independently of the projection of the stored sign used in the first converse.

**Attainment.** The binary Hamming rate–distortion theorem gives a block reconstruction with mean bit error $e_L\to d$. For $0<r<1$ a random codebook provides a direct construction. For any $d<e<1/2$, draw $\lfloor2^{Lr}\rfloor$ independent uniform codewords. A Hamming ball of relative radius $e$ has normalized volume $2^{-L(1-h_2(e)+o(1))}$. The probability that it contains no codeword vanishes for each input. A nearest-codeword encoder therefore has expected mean distortion at most $e+o(1)$ and some deterministic codebook does at least as well. Taking $e\downarrow d$ gives a sequence with limiting upper distortion $d$. The converse bounds every reconstruction correlation $1-2e_L$ by $c$, giving the matching lower distortion [10].

Randomly permute coordinates and apply a uniform public sign mask before encoding, then invert both operations. For every fixed string and coordinate, the reconstructed sign $\hat s_i$ has conditional mean $c_Ls_i$ with $c_L=1-2e_L$. A separate sampler can attenuate to $\min(v,c_L)$ and a forecaster can use $D=1/2+xc_L\hat s_i$. This gives separate loss $x^2(1-c_L^2)$. For the common dial take $\eta_L=\max(\eta,(v-c_L)/2)$, $k_L=\max(xc_L,(x-\eta_L)/c_L)$ and display $D=1/2+k_L\hat s_i$ for $c_L>0$. Every cell then has error at most $\eta_L$. Its actual average squared error on each query is $k_L^2-2xk_Lc_L+x^2=h(v,c_L^2,\eta_L)$. Both scores converge to the stated values. At $v-2\eta=c$ the limiting tolerance may be approached from above. At rate zero a constant display gives $\rho=x^2$ for $\eta\ge x$. At rate one the entire word is available and $D=q$ attains zero excess.

For $r=v=1/2$ and $\eta=0$ the two limits are $0.02448043$ and $0.04024315$. As a separate finite example, use the binary $[7,4]$ Hamming code at rate $4/7$ bit per source sign. Its 16 radius-one balls partition the 128 words, so that each error vector, zero or one of seven single flips, occurs equally often after masking. Thus $c_L=3/4$. At $v=1/2$ exact sampling costs $7/256$ for separate readouts and $7/144$ for the common dial with this code.

## S8. Which parts of a cat box carry phase evidence?

Let $\lvert A\rangle,\lvert D\rangle$ be orthogonal branch states of the cat and trigger, and $\lvert m_A\rangle,\lvert m_D\rangle$ orthogonal pointer states. Set $\lvert 0_L\rangle=\lvert A,m_A\rangle$, $\lvert 1_L\rangle=\lvert D,m_D\rangle$, $\lvert a\rangle=\lvert 0_L,e_A\rangle$ and $\lvert d\rangle=\lvert 1_L,e_D\rangle$. The normalized conditional marks $e_A,e_D$ need not be orthogonal. Compare two equally likely preparation procedures, with a calibrated relative phase $\phi$,

$$
\lvert\psi_\phi\rangle=(\lvert a\rangle+e^{i\phi}\lvert d\rangle)/\sqrt2,\qquad
\omega_{\mathrm{mix}}=(\lvert a\rangle\langle a\rvert+\lvert d\rangle\langle d\rvert)/2.
$$

The mixed control is the equal incoherent mixture on the two-branch subspace. The reader has the specified phase reference. The referee keeps the procedure label, any randomization key used to dephase the control and any purifying reference. In a separate calibration ensemble a fair classical branch label can be read perfectly from the pointer. To establish agreement between branch and pointer one measures the pair on calibration trials. On the two procedure labels above the pointer marginals coincide. Pointer copying can preserve an initial writing error along with the recorded value. The cat example extends Schrödinger’s thought experiment [11]. Path information and fringe visibility have a separate quantitative comparison in interferometry [12].

**Trace norm and phase convention.** For a difference of two states $\Delta$, let $D_{\mathrm{tr}}=\lVert\Delta\rVert_1/2$. With equal priors, maximizing the probability of correct classification amounts to projecting onto the positive eigenspace of $\Delta$. Since $\operatorname{Tr}\Delta=0$, this gives $P_{\mathrm{guess}}=(1+D_{\mathrm{tr}})/2$. In the global branch basis $\Delta$ has only the off-diagonal entries $e^{-i\phi}/2$ and $e^{i\phi}/2$. In particular the matched observable is

$$
O_\phi=e^{-i\phi}\lvert a\rangle\langle d\rvert+e^{i\phi}\lvert d\rangle\langle a\rvert.
$$

It maps $\lvert a\rangle$ to $e^{i\phi}\lvert d\rangle$, hence $O_\phi\lvert\psi_\phi\rangle=\lvert\psi_\phi\rangle$, while $\operatorname{Tr}(O_\phi\omega_{\mathrm{mix}})=0$. Tracing out the marks multiplies the upper off-diagonal by $\langle e_D\mid e_A\rangle$. The surviving block has eigenvalues $\pm g/2$ with $g=\lvert\langle e_D\mid e_A\rangle\rvert$. Tracing out the cat kills this term because its branch states are orthogonal. Thus the pointer, joint cat and pointer, and full box have trace distances $0,g/2,1/2$ and respective single-trial success probabilities $1/2,1/2+g/4,3/4$. Each probability concerns a single draw from the specified labelled ensemble. Repeated preparations estimate the success rate [6].

**Partial access.** Allow branch weights $p,1-p$ and multiply the coherent upper off-diagonal by $\kappa$ with $\lvert\kappa\rvert\le1$, retaining the same diagonal control. Access includes the cat, pointer and a subset $K$ of the marks. Write $C_K=\operatorname{Tr}_{\bar K}(\lvert e_A\rangle\langle e_D\rvert)$. In the two orthogonal logical branches the difference is an off-diagonal operator block with upper element $\alpha C_K$ and lower element its adjoint, where $\alpha=e^{-i\phi}\kappa\sqrt{p(1-p)}$. A singular-value decomposition gives eigenvalue pairs $\pm\lvert\alpha\rvert\sigma_k(C_K)$, so

$$
D_{\mathrm{tr}}(K)=\lvert\kappa\rvert\sqrt{p(1-p)}\,\lVert C_K\rVert_1.
$$

For conditionally pure *product* marks, $C_K$ is a rank-one outer product times the overlaps of the discarded marks. Consequently $\lVert C_K\rVert_1=\prod_{i\notin K}g_i$. Ideal coherent reversal of the retained writes and a balanced interferometer give visibility $2D_{\mathrm{tr}}(K)$. For three marks with overlaps $0.7$ and balanced pure branches, recovering zero through three marks gives visibilities $0.343,0.49,0.7,1$. An inaccessible orthogonal copy suppresses local phase contrast. For a single pure mark with overlap $g_i$ the *branch* label, with equal priors, can be guessed with probability $(1+\sqrt{1-g_i^2})/2$.

The same expression admits an interpretation in terms of what is left outside the port. Write the two pure mark states as coefficient matrices $A,D$, with rows for $K$ and columns for $\bar K$. Then $C_K=AD^\dagger$, and the omitted-system marginals are $(A^\dagger A)^{\mathsf T}$ and $(D^\dagger D)^{\mathsf T}$. Polar decomposition gives $\|AD^\dagger\|_1=\|\sqrt{A^\dagger A}\sqrt{D^\dagger D}\|_1$. Transposition and interchange preserve these singular values. The factor $\|C_K\|_1$ therefore equals the *root fidelity* of the two omitted-system marginals, $\|\sqrt{\rho_{\bar K}^{A}}\sqrt{\rho_{\bar K}^{D}}\|_1$. Its square is the corresponding transition probability [13]. Equal omitted marginals allow the retained systems to recover all of the available contrast. Orthogonal omitted supports remove it.

For correlated marks take $e_A=\Phi^+$ and $e_D=\Phi^-$, where $\lvert\Phi^\pm\rangle=(\lvert00\rangle\pm\lvert11\rangle)/\sqrt2$. Each individual mark has the same branch-conditioned marginal $I/2$. With both marks discarded the cross term is zero. Retaining **either one** and tracing its partner gives $C_K=Z/2$, of trace norm one. Joint access to **cat, pointer and that one mark** therefore already gives the full balanced trace distance $1/2$ to the incoherent control. In this example the product of the calibrated phase observable on the logical system and $Z$ on the retained mark has expectations one and zero. Environment-assisted recovery from a cross coherence operator is treated by Miatto and colleagues [14].

## S9. Two scores for a measurement made before the question

A referee first chooses a task. On the branch task a fair label selects the $+Z$ or $-Z$ state of the logical qubit. On the history task a fair label selects either $(I+sgX)/2$ or $I/2$. An independent fair phase tag $s\in\{-1,1\}$ is present on both tasks and affects only the coherent history state. The overlap $0\le g\le1$ is fixed. The early reader measures once while blind to both task and tag. It retains an unrestricted classical transcript and learns the task and tag only after locking the outcome. It then uses the transcript to infer the branch or procedure label. The late reader retains the qubit until that announcement and chooses its measurement then. The equalities use all trials. Averaging over the hidden tag and label gives $I/2$ on each task. This is a measurement with postmeasurement information [15].

Write each early effect as $E_\ell=e_\ell(I+\boldsymbol u_\ell\cdot\boldsymbol\sigma)$, with $e_\ell\ge0$, $\sum_\ell e_\ell=1$, $\sum_\ell e_\ell\boldsymbol u_\ell=0$ and $\lVert\boldsymbol u_\ell\rVert\le1$. This covers public measurement choices by including their result in $\ell$. Integrals apply to continuous transcripts.

**Hard decisions.** For either task define $b=2P_{\mathrm{guess}}-1$. This is the total variation distance between the two equally likely label laws on the available transcript. The branch response probabilities are $e_\ell(1\pm u_{\ell z})$, and the history probabilities conditional on $s$ are $e_\ell(1+sgu_{\ell x})$ and $e_\ell$. Thus

$$
b_Z=\sum_\ell e_\ell\lvert u_{\ell z}\rvert,\qquad
b_H=\frac g2\sum_\ell e_\ell\lvert u_{\ell x}\rvert,\qquad
b_Z^2+(2b_H/g)^2\le1\quad(g>0).
$$

The last step is the triangle inequality for the weighted sum of the two-component vectors $(\lvert u_{\ell z}\rvert,\lvert u_{\ell x}\rvert)$, each of norm at most one. Measuring $\cos\theta\,Z+\sin\theta\,X$ for $0\le\theta\le\pi/2$ attains the whole upper arc. After announcement the late reader chooses $Z$ or the calibrated $sX$, reaching $(1,g/2)$. The best equally weighted early and late mean successes are $1/2+\sqrt{1+g^2/4}/4$ and $3/4+g/8$. At $g=1/2$ these are $0.75769410$ and $0.8125$.

**Probability forecasts.** Define the Brier gain $G$ as the decrease in loss from the blind risk $1/4$. For an optimal forecast it is the mean squared deviation of the posterior from $1/2$. The branch posterior is $(1+u_{\ell z})/2$. On a history trial put $a=sgu_{\ell x}$. Its coherent-label posterior is $(1+a)/(2+a)$ and its outcome probability given $s$ is $e_\ell(2+a)/2$. Weighting by this probability and averaging the two tags gives

$$
G_Z=\tfrac14\sum_\ell e_\ell u_{\ell z}^2,\qquad
G_H=\sum_\ell\frac{e_\ell g^2u_{\ell x}^2}{4(4-g^2u_{\ell x}^2)}.
$$

Each optimal late axis has gain $G_Z^*=1/4$ or $G_H^*=g^2/[4(4-g^2)]$. For $g>0$ the early frontier is the straight line

$$
\frac{G_Z}{G_Z^*}+\frac{G_H}{G_H^*}\le1.
$$

Indeed $(4-g^2)t/(4-g^2t)\le t$ for $0\le t\le1$. Apply this to $t=u_{\ell x}^2$ and use $u_{\ell z}^2+u_{\ell x}^2\le1$ on every outcome. Randomizing between sharp $Z$ and sharp $X$ while keeping the chosen axis attains the entire line. At $g=1$ the $45^\circ$ axis and a fair axis lottery give biases $(1/\sqrt2,1/(2\sqrt2))$ and $(1/2,1/4)$. Their branch gains are both $1/8$, and their history gains are $1/28$ and $1/24$. The history Brier advantage of the lottery is $1/168$. At $g=1/2$ a sharp $X$ gives history posteriors $3/5$ and $1/3$ with weights $5/8$ and $3/8$, hence $G_H^*=1/60$.

For $g=0$ the history states coincide, giving zero history bias and gain. With an undisclosed fair tag they also coincide after phase averaging. Revealing the tag *before* early measurement changes the Brier bound. For example, at $g=1$ use three effects of weight $1/3$ with $(u_x,u_z)=(-s,0),(s/2,\sqrt3/2),(s/2,-\sqrt3/2)$. Their sum is the identity. The branch gain is $1/8$ and the history posteriors are $0,3/5,3/5$, with outcome probabilities $1/6,5/12,5/12$. The normalized gain sum is $11/10$.

**Late-arm depolarization.** Apply isotropic Bloch shrinkage $0\le\gamma\le1$ only to the late reader, using the same calibrated $g>0$ on both arms. The late hard-decision point becomes $(\gamma,\gamma g/2)$. It lies outside the early ellipse exactly when $\gamma>1/\sqrt2$, and beats the best equally weighted mean exactly when

$$
\gamma>\frac{\sqrt{1+g^2/4}}{1+g/2}.
$$

The second threshold is $\sqrt{17}/5$ at $g=1/2$. Equality touches the corresponding bound. The Brier gains obey a different threshold. Relative to the noiseless single-task gains, the late components are $\gamma^2$ and $\gamma^2(4-g^2)/(4-g^2\gamma^2)$. Their sum exceeds one for $\gamma>\sqrt{2/(2+\sqrt{4-g^2})}$. Testing either pair experimentally requires joint uncertainty for its two scores and independent calibration of the overlap, including losses and failed trials in the registered counting rule.

**Route identification with one inverse gate.** In two specified circuits the logical 1 controls the same real rotation on blank mark $R$ or blank mark $E$. The rotation sends $\lvert0\rangle$ to $g\lvert0\rangle+\sqrt{1-g^2}\lvert1\rangle$, and its inverse has the same blank-state overlap $g$. Take a fair input phase tag $s$. Direct $X$ visibility is $g$ on both routes. A controlled inverse on the written mark restores visibility to 1. On the blank mark it creates another overlap factor, leaving visibility $g^2$. If the $R$-route fraction is $\lambda$ and the direct and two inverse arms are assigned independently of the route, the reversal contrasts satisfy $V_R-V_E=(2\lambda-1)(1-g^2)$ and $V_R+V_E=1+g^2$.

For equal route priors apply just the $R$ inverse, measure logical $X$, discard both marks and lock outcome $z$. Then disclose $s$. The entire decision transcript is $(z,s)$. The statistic $sz$ equals $+1$ with probability 1 on the $R$ route and $(1+g^2)/2$ on the $E$ route. The best single-trial route decision therefore succeeds with probability $1/2+(1-g^2)/4=11/16$ at $g=1/2$. If instead the full joint quantum state survives until $s$ is known, the candidate pure states have overlap $(1+g^2)/2$ before or after their common inverse. The Helstrom success then equals $(1+\sqrt{1-[(1+g^2)/2]^2})/2$, about $0.890312$ at the same overlap. The intervention, output registers and announcement time specify the operational meaning of each number [6].

## S10. A thermal writer and the work of resetting a physical bit

Clamp a fair sign $s$ and equilibrate a probe sign $x$ with Hamiltonian $H_s(x)=-Jsx$ in a single thermal bath at positive temperature $T$. With $\beta=1/(k_{\mathrm{B}}T)$ the canonical law and resulting posterior are

$$
\Pr(x\mid s)=\frac{e^{\beta Jsx}}{2\cosh(\beta J)},\qquad
\mathbb E(sx)=\tanh(\beta J)=v,\qquad
\ln\frac{\Pr(s=1\mid x)}{\Pr(s=-1\mid x)}=2\beta Jx.
$$

Thus $I_2(s{:}x)=1-h_2((1+v)/2)$ bit. At $\beta J=(\ln3)/2$ this gives $0.18872188$ bit. The microstate weights decay exponentially with energy. Energy marginals include the degeneracy of each level. Clamping, relaxation, freezing and disconnection specify which system writes the mark [16].

**Reset protocol.** The binary register to be erased contains the actual event $B$. The controller can read classical side information $H$, condition its protocol on $H$ and return $H$ intact. The bath initially has its equilibrium distribution independently of the registers. The logical sectors have equal free energies, their common free-energy level is the same at the two endpoints, and they are decoupled from $H$ there. Internal degrees of freedom are in conditional thermal equilibrium, or are represented by degenerate logical levels. Work is positive when supplied to the register. For a reset to a fixed blank state in the reversible limit,

$$
W_{\mathrm{in}}^*(H)=k_{\mathrm{B}}T\ln2\,H_2(B\mid H).
$$

For fixed $h$ the endpoint nonequilibrium free energy increases by $-k_{\mathrm{B}}T\sum_b p_h(b)\ln p_h(b)$, where $p_h(b)=\Pr(B=b\mid h)$. The isothermal work inequality gives the lower bound. To attain the infimum, start with degenerate energies zero and quench to $E_h(b)=-k_{\mathrm{B}}T\ln p_h(b)$. The initial conditional distribution is now Gibbs with partition function one. Quasistatically transfer its probability to the blank state along spectra with partition function one. The equilibrium free energy stays constant in this step. Isolate the empty sector and restore the original energies. The quench supplies the stated entropy cost. Perfect emptying and initially vanishing probabilities are limiting cases. Averaging over the retained $h$ gives the formula [17,18,19].

For the same event register and fixed $j$, let $Z=(M,R)$. The two attainable work infima differ by

$$
W_{\mathrm{in}}^*(Z,j)-W_{\mathrm{in}}^*(Z,U,j)
=k_{\mathrm{B}}T\ln2\,I_2(B{:}U\mid Z,J=j).
$$

Here $B$ has independent event noise, so adding $U$ reduces the conditional entropy to $H_2(B\mid U,j)$. In the half-visible equal coordinate lottery the event entropy on a hit is $h_2(3/4)$ and on a miss it is one bit. Retaining $U$ saves $[1-h_2(3/4)]/2=0.09436094$ bit of log loss, or $0.06540602\,k_{\mathrm{B}}T$ of reversible mean input work per reset.

**Generated-sample control.** Reset a register holding the reader's generated sample $Y$ instead. For exact sampling, $\Pr(Y=1\mid U,j)=\Pr(B=1\mid U,j)$ in every cell. If $Y$ is generated from $Z,j$ and fresh private randomness, $Y$ is conditionally independent of $U$ given $Z,j$. The corresponding incremental work advantage from adding $U$ is exactly $k_{\mathrm{B}}T\ln2\,I_2(Y{:}U\mid Z,j)=0$. This comparison keeps the two conditional marginals identical while changing which physical bit is erased.

**Changing the register at fixed side information.** Fix $j$, suppress it in the conditioning, and set $Z=(M,R)$. The two fresh-noise assumptions give $B\perp Z\mid U$ and $Y\perp U\mid Z$. Exact cell matching identifies $H(B\mid U)$ with $H(Y\mid U)$. Hence $I(B;U\mid Z)=H(B\mid Z)-H(B\mid U)$ and $I(Y;Z\mid U)=H(Y\mid U)-H(Y\mid Z)$. Adding proves the identity in the main text. In the equal lottery $H(B\mid Z)=[1+h_2(3/4)]/2$, $H(Y\mid U)=h_2(3/4)$ and $H(Y\mid Z)=1/2$ bit. The two nonnegative contributions to the entropy gap are $0.09436094$ and $0.31127812$ bit. Multiplication by $k_{\mathrm B}T\ln2$ gives the work difference for two otherwise identical target registers under the specified reversible protocol. Equality of the conditional source laws alone does not fix that difference.

A controller can also set its spectrum using the displayed Bernoulli law $Q_D$ instead of the true conditional law $P_{B\mid D}$. After the quench let the register equilibrate at that spectrum and use the same normalized quasistatic path. The first step now costs the cross entropy, giving excess mean input work $k_{\mathrm{B}}T\,\mathbb E D_{\mathrm{KL}}(P_{B\mid D}\Vert Q_D)$, with natural logarithms. For the three-bit majority of S6 clipped to $0.1,0.9$, the external event agrees with the displayed sign with probability $5/8$. The cell error is $0.05$ and the work excess is $[(5/8)\ln((5/8)/0.9)+(3/8)\ln((3/8)/0.1)]k_{\mathrm{B}}T=0.26775649\,k_{\mathrm{B}}T$. A full device balance includes the controller, side-information preparation, coupling and restoration of all non-returned registers. With $Q_{\mathrm{bath}}$ positive into the bath the first law reads $W_{\mathrm{in}}=\Delta E+Q_{\mathrm{bath}}$. Calorimetry therefore determines work on a closed cycle with $\Delta E=0$, or with a separate determination of the internal-energy change.

## Reproducing the finite certificates

 For a reproducible enumeration, order the $2^n$ input words lexicographically. Give the first word cell label zero. Recursively assign each next word a label from zero through the smaller of $m-1$ and one plus the largest label already used. Each completed restricted-growth string represents one unlabelled partition. For each nonempty cell $K$ and query $j$, accumulate $B_{Kj}=\sum_{s\in K}s_j$. The cell contributes $|B_{Kj}|/2^n$ to $C_j$ and $B_{Kj}^2/(2^n|K|)$ to $A_j$. Average over coordinates for the symmetric cases and retain the upper boundary of the convex hull of the rational points. The five-coordinate binary calculation uses the compression in S2 to restrict the scan to monotone functions. For a direct cellwise test, average the construction over every input sign mask at each fixed input and query, then compute the loss against a separately drawn event. These steps reproduce the enumeration underlying Fig. 1 and tables S1–S2.

## Author contributions and AI use

Chuanyang Liu proposed the central ideas, key insights and formulas, conceived the principal experimental designs and their rationale, and devised the structure of the paper. GPT-6.2 Astra wrote the full manuscript, performed the detailed calculations, polished the text, formatted the manuscript and carried out the final reference checks.

## References

1. Blackwell, D. Equivalent Comparisons of Experiments. *The Annals of Mathematical Statistics* **24**(2), 265–272 (1953). [DOI](<https://doi.org/10.1214/aoms/1177729032>)
2. Gneiting, T. & Raftery, A. E. Strictly Proper Scoring Rules, Prediction, and Estimation. *Journal of the American Statistical Association* **102**(477), 359–378 (2007). [DOI](<https://doi.org/10.1198/016214506000001437>)
3. Ambainis, A., Leung, D., Mancinska, L. & Ozols, M. Quantum random access codes with shared randomness. *arXiv*, 0810.2937 (2008), version 3 (2009). [arXiv](<https://arxiv.org/abs/0810.2937>)
4. Bickel, P. J. & Mallows, C. L. A Note on Unbiased Bayes Estimates. *The American Statistician* **42**(2), 132–134 (1988). [DOI](<https://doi.org/10.1080/00031305.1988.10475543>)
5. Bickel, P. J. & Blackwell, D. A Note on Bayes Estimates. *The Annals of Mathematical Statistics* **38**(6), 1907–1911 (1967). [DOI](<https://doi.org/10.1214/aoms/1177698625>)
6. Helstrom, C. W. Quantum detection and estimation theory. *Journal of Statistical Physics* **1**(2), 231–252 (1969). [DOI](<https://doi.org/10.1007/BF01007479>)
7. Personick, S. Application of quantum estimation theory to analog communication over quantum channels. *IEEE Transactions on Information Theory* **17**(3), 240–246 (1971). [DOI](<https://doi.org/10.1109/TIT.1971.1054643>)
8. Braunstein, S. L. & Caves, C. M. Statistical distance and the geometry of quantum states. *Physical Review Letters* **72**(22), 3439–3443 (1994). [DOI](<https://doi.org/10.1103/PhysRevLett.72.3439>)
9. Suzuki, T. Exact rigidity of optimal (n, n−1) quantum random access codes. *arXiv*, 2612.05055, version 1 (2026). [arXiv](<https://arxiv.org/abs/2612.05055>)
10. Shannon, C. E. Coding theorems for a discrete source with a fidelity criterion. In *Claude Elwood Shannon: Collected Papers* (eds Sloane, N. J. A. & Wyner, A. D.), 325–350 (IEEE Press, 1993). Originally published in *IRE International Convention Record* **7**, part 4, 142–163 (1959). [DOI](<https://doi.org/10.1109/9780470544242.ch21>)
11. Schrödinger, E. Die gegenwärtige Situation in der Quantenmechanik. *Die Naturwissenschaften* **23**(48), 807–812 (1935). [DOI](<https://doi.org/10.1007/BF01491891>)
12. Englert, B.-G. Fringe Visibility and Which-Way Information: An Inequality. *Physical Review Letters* **77**(11), 2154–2157 (1996). [DOI](<https://doi.org/10.1103/PhysRevLett.77.2154>)
13. Uhlmann, A. The “transition probability” in the state space of a *-algebra. *Reports on Mathematical Physics* **9**, 273–279 (1976). [DOI](<https://doi.org/10.1016/0034-4877(76)90060-4>)
14. Miatto, F. M., Piché, K., Brougham, T. & Boyd, R. W. Recovering full coherence in a qubit by measuring half of its environment. *Physical Review A* **92**(6), 062331 (2015). [DOI](<https://doi.org/10.1103/PhysRevA.92.062331>)
15. Carmeli, C., Heinosaari, T. & Toigo, A. State discrimination with postmeasurement information and incompatibility of quantum measurements. *Physical Review A* **98**(1), 012126 (2018). [DOI](<https://doi.org/10.1103/PhysRevA.98.012126>)
16. Jaynes, E. T. Information Theory and Statistical Mechanics. *Physical Review* **106**(4), 620–630 (1957). [DOI](<https://doi.org/10.1103/PhysRev.106.620>)
17. Landauer, R. Irreversibility and Heat Generation in the Computing Process. *IBM Journal of Research and Development* **5**(3), 183–191 (1961). [DOI](<https://doi.org/10.1147/rd.53.0183>)
18. Sagawa, T. & Ueda, M. Minimal Energy Cost for Thermodynamic Information Processing: Measurement and Information Erasure. *Physical Review Letters* **102**(25), 250602 (2009). [DOI](<https://doi.org/10.1103/PhysRevLett.102.250602>)
19. del Rio, L., Åberg, J., Renner, R., Dahlsten, O. & Vedral, V. The thermodynamic meaning of negative entropy. *Nature* **474**(7349), 61–63 (2011). [DOI](<https://doi.org/10.1038/nature10123>)
