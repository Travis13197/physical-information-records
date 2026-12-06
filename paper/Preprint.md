# Some Thoughts on the Nature of Information: The Observer Is the Creator

Chuanyang Liu^\*^

National University of Defense Technology, Changsha, China

\* Corresponding author, Chuanyang Liu · [liuchuanyang13@nudt.edu.cn](mailto:liuchuanyang13@nudt.edu.cn)

## Abstract

What is the physical nature of information? We propose that an interaction creates a record when it leaves a difference at the source readable in another system after contact ends. An astronomical plate preserves evidence of a star’s position even when the image alone cannot identify the exposure. In this sense the observer is the creator of the record. For independent fair input bits, shared randomness and a question disclosed after writing, we characterize exactly how well the same classical record can serve a sampler and a forecaster. A reader can reproduce the event probabilities for every preparation and still lose evidence about the external event on that trial. In a model of Schrödinger’s cat, faithful pointer copies agree on a branch reading while coherent control of the box can reveal phase evidence absent from those copies. In the classical model, the external event bit and its generated replacement can require different mean work to erase under identical isothermal controls in the reversible limit because their correlations with the record differ. One physical basis of scientific objectivity lies in a second observer’s ability to trace a reading to its source and test it through an independent observation that could expose an error shared by every copy.

## How a distinction enters an observer’s history

Two stationary marks can leave an image of their separation in a single exposure. The time order belongs to the acquisition of the evidence. Even the receiver’s visible state can stay still. Set a register to zero and wire it to copy a switch. On a trial with input zero its reading stays at zero, and the copying interaction was engaged on this trial. The same wiring would have set it to one on the other preparation. **The receiver qualifies as an observer by what happened to it and by the difference another preparation could have made in that encounter.**

Let $u$ denote a preparation. An interface $\mathcal I$ specifies the accessible carriers, controls and observation time. A readout $r$ at that interface gives a distribution $P_r(\cdot\mid u)$. The largest separation of two such laws, measured in total variation (TV), is

$$
d_{\mathcal I}(u,u')=\sup_{r\in\mathcal I}\operatorname{TV}\!\left[P_r(\cdot\mid u),P_r(\cdot\mid u')\right].
$$

With unrestricted classical decisions on the readout and equally likely alternatives, the supremum of the single-trial success probability is $(1+d_{\mathcal I})/2$. Applying the test after disconnecting the source asks what survived in the carrier. Adding a port can only increase this supremum or leave it unchanged if the old readout still works with the new port idle. Operational equivalence characterizes preparations by their responses to tests, and constructor theory characterizes a medium by the transformations it permits [1,2].

Three plates have the same pattern. One was exposed last night, one was copied from that plate and the third was printed from an unrelated image. As the original fades, its copy may give the better measurement of stellar position. If all accessible scans have identical laws under two candidate histories, even the best scan guesses the history with probability $1/2$ at equal priors. A shutter log that links this plate to a specific exposure supplies evidence linking this particular mark to the night’s observation. Two clocks set by a common pulse show how a record can also support an inference about something that never wrote on it. Reading one today supplies evidence about the other, although the pulse wrote on both [3,4]. The plate has an acquisition history even when the surviving image leaves that history undecidable.

The sampling time can itself decide what goes on record. Compare symmetric switches with transition rates $k$ and $4k$ in each direction. At equilibrium both spend half their time on. In two nondisturbing readings of the same switch separated by time $t$, the probabilities of a change differ by $(e^{-2kt}-e^{-8kt})/2$. At $kt=\ln(4)/6$ the difference reaches $0.23624$ to five decimal places. An observer who keeps the second exposure alongside the first has created evidence about a rate.

## How a readable distinction acquires a measure in bits

Two lamps light up half the time. One copies a fair switch and one obeys an independent coin. Their output entropies agree, yet only the wired lamp improves a forecast of the switch. A physical writer $K(m\mid u)$ takes the source preparation into a memory state $m$. A reader $V(y\mid m)$ obtains the outcome $y$. When the reader has access to the source only through the memory, these two laws specify the channel $W(y\mid u)=\sum_m V(y\mid m)K(m\mid u)$. A preparation law $\pi(u)$ then gives the joint distribution $\pi(u)W(y\mid u)$. **By choosing where and when to sample, the observer specifies the channel whose information can be measured.** The distinction matters whenever engineering, statistical and thermodynamic uses of information meet [5,6].

If a continuous surprise function adds for independent events and assigns one bit to an event of probability $1/2$, then $s(pq)=s(p)+s(q)$ gives $s(p)=-\log_2p$. Averaging by occurrence gives the Shannon entropy $H(Y)=-\sum_y p(y)\log_2p(y)$. The grouping rule weights the uncertainty within each group by that group’s probability [7]. Additivity on independent systems alone admits other entropies [8]. With base-2 log loss, the wired lamp reduces the optimal expected loss for forecasting the switch by $I(U;Y)=H(U)-H(U\mid Y)$, one bit for the faithful copy and zero for the noise lamp. For a finite ensemble with positive prior masses, write $W_u=W(\cdot\mid u)$ and $\bar W=\sum_u\pi(u)W_u$. Then $I(U;Y)=\sum_u\pi(u)D_{\mathrm{KL,2}}(W_u\Vert\bar W)$ is the mean divergence of each output law from the mixture, in bits. It is positive exactly when at least two such laws differ. Further processing of $Y$ can only preserve or reduce this information. Ten perfect copies of the faithful reading still give one bit collectively about the fair switch.

A reader who wants to transmit the readings faces another question. For $N$ independent draws from the same finite source, the optimal mean length of a lossless binary prefix code satisfies $NH(U)\le L_N^*<NH(U)+1$. For a finite discrete memoryless channel, equiprobable messages, no feedback or input-cost constraint, and vanishing block error, the asymptotic capacity is $\max_\pi I(U;Y)$ bits per use [5,9]. Allowing mean distortion at most $D_0$ gives a finite memoryless source a rate–distortion function, the minimum of $I(U;\widehat U)$ over admissible reconstruction laws for the chosen single-letter distortion [10]. Assigning a shortest program to an individual string additionally requires a choice of universal description machine [11]. The astronomer’s plate supplies a mark to all these readers. Its frequency, its predictive value and the cost of describing its particular pattern answer different questions.

## What evidence survives in a single bit?

A writer sees two independent fair bits $U=(U_1,U_2)$, seals one classical bit $M$ and disconnects the source. A referee then draws a fair query $J$, independently of the preparation and all writing randomness. Equivalently, each fixed query can be tested on the same fair source ensemble. Writer and reader share a public seed $R$ independent of $U$ and $J$. For $J=j$, the referee’s apparatus produces a binary event $B$ with probability $q_j(u)=[1+v_j(2u_j-1)]/2$ of one, where $0\le v_j\le1$ is the visibility. Given $(u,j)$, its noise is fresh and independent of the writer and reader. The apparatus receives no feedback. A sampler uses the record and its own randomness to generate $Y$. A forecaster must lock a probability $D$ before the actual $B$ occurs. One use is chosen per trial.

The sampler is judged on every preparation–query pair. Let $P_Y^{u,j}$ and $P_B^{u,j}$ denote the two conditional laws, averaged over the public seed and other allowed randomness within each cell. The worst cell sets the sampling fidelity

$$
F=1-\max_{u,j}\operatorname{TV}(P_Y^{u,j},P_B^{u,j}).
$$

The forecaster incurs the single-event Brier loss $(B-D)^2$. On each query, subtract the full-input Bayes risk $\mathbb E[q_j(1-q_j)\mid J=j]$ from its mean loss. Write $L_j$ for this excess. Conditional independence gives

$$
L_j=\mathbb E[(D-q_j(U))^2\mid J=j],\qquad \rho=\max_j L_j.
$$

The posterior-mean report minimizes this excess under the Brier score [12]. At this optimum the excess is the uncertainty about the event probability that remains after reading the record. Random access codes use a late query to score recovery of a source bit [13]. Channel synthesis asks a reader to generate a prescribed law under communication and randomness constraints [14]. Earlier quantizers have served reconstruction and prediction [15], and a fixed encoder can support different distortion and perception objectives [16]. Banerjee and Montúfar relate channel approximation to a gap in decision risk [17]. Here each preparation is tested separately, and the forecast is scored on a fresh external event paired to that trial.

At $v_1=v_2=1/2$, let a public fair coin choose which coordinate to store. On a hit the sampler returns the bit, on a miss it tosses a fresh fair coin. All eight target laws are reproduced exactly. The forecaster reports $1/4$ or $3/4$ on a hit and $1/2$ on a miss. The absolute Brier risks with no record, the optimal one-bit record and the full input are $8/32$, $7/32$ and $6/32$, respectively. The minimum excess is $1/32$ with or without the exact-sampling requirement. Under log loss the optimal excess is $[1-h_2(3/4)]/2=0.09436094\ldots$ bits per forecast, where $h_2$ is binary entropy in bits. **The reader can create the missing randomness for a sample. What it knows about the referee’s event on this trial depends on what the writer kept.**

What must this writer keep for either use? For $n$ fair independent bits and at most $m$ messages, a partition $f$ gives each query a posterior bias $T_j=\mathbb E[2U_j-1\mid f(U)]$. The two relevant posterior moments are

$$
C_j=\mathbb E\lvert T_j\rvert,\qquad A_j=\mathbb E[T_j^2].
$$

The first sets the available sampling correlation. The second gives the recoverable fraction of the input sign’s variance. Both must come from the same mixture of writers. To test a sampler, hold the preparation fixed and average over the messages it could leave. To forecast, hold the message and public seed fixed and average over the preparations still compatible with them. Let $\lambda_f$ be the probability of choosing partition $f$, with nonnegative weights summing to one. A worst-cell sampling tolerance $\eta=1-F$ and a worst-query excess at most $\rho$ are jointly attainable precisely when the same weights satisfy, for every query $j$,

$$
\sum_f\lambda_f C_j(f)\ge (v_j-2\eta)_+,\qquad \frac{v_j^2}{4}\left(1-\sum_f\lambda_f A_j(f)\right)\le\rho.
$$

Here $(z)_+=\max(z,0)$. Public random sign flips make the sampling correlation attainable in every preparation cell (Fig. 1 and sections S1–S2). The optimal forecaster reaches full-input precision on all queries precisely when the record determines $Q(U)=(q_j(U))_j$ almost surely (S1). Preserving the risks of every later decision calls for statistical sufficiency [18,19].

Two referees can receive the same preparation and query, and use independent noise to generate two events with the same probability. Replacing one event with the other preserves the joint law of the submitted forecast and the scored event. **A forecast tests what the record says about an event probability. Attributing this particular datum to one of the referees takes a trial-linked acquisition record.**

![Sampling and forecasting frontiers of classical and quantum records](figures/frontier_en.png)

**Fig. 1. Forecasting with a prescribed sampling fidelity.** Each curve gives the minimum worst-query Brier excess $\rho$ for a required minimum fidelity $F$, using the same writer and separate readouts. **a**, Two input bits. At visibilities $(4/5,1/5)$ the classical curve rises from $4/425$ to $4/125$, while the qubit stays at $4/425$. The dashed line shows the common result for the two carriers at $(1/2,1/2)$. **b**, One classical bit for $n=3,4,5$ inputs at visibility $1/2$. **c**, $m=2,3,4$ classical messages for three inputs at visibility $0.7$. Right endpoints mark the largest attainable fidelity. Only the high-fidelity parts of the curves are shown.

A common dial imposes a further condition. It displays one number $D\in[0,1]$ that supplies the sampling coin’s bias and serves unchanged as the forecast. Table 1 gives the minimum of $\rho$ for each column, allowing the writer to be optimized anew. Within either dual-use column the two readers must use the same writer. The qubit protocols use a single qubit with no preshared entanglement. Section S5 bounds the sum of the recoverable variance fractions for arbitrary qubit encodings and readouts. Orthogonal Pauli measurements attain that bound for the two- and three-coordinate entries.

**Table 1. Minimum worst-query Brier excess over the full-input forecast.**

| Preparation and carrier | Forecast alone | Separate readouts, $F=1$ | Common dial, $F=1$ |
|---|---:|---:|---:|
| Two bits, $v=(4/5,1/5)$, one classical bit | $4/425$ | $4/125$ | $1/25$ |
| Same inputs, one qubit | $4/425$ | $4/425$ | $1/25$ |
| Two bits at half visibility, either carrier | $1/32$ | $1/32$ | $1/16$ |
| Three bits at half visibility, one classical bit | $1/24$ | $3/64$ | $3/16$ |
| Three bits at half visibility, one qubit | $1/24$ | $1/24$ | $1/8$ |

For $v=(4/5,1/5)$, the optimal classical coordinate lottery assigns the first bit a fraction $16/17$ for forecasting alone and $4/5$ when its writer must also sample exactly. The **3.4-fold** increase, $(4/125)/(4/425)$, is a ratio of optimized **excess** risks over full input. For those same two lotteries, the worst absolute risks are 0.249412 and 0.248000, respectively. The ordering reverses because the two queries have different irreducible event noise. Other exact samplers can use different partitions and incur greater forecast loss. For three half-visible queries, saturation forces a one-bit classical writer to use signed majority partitions. At this endpoint its common dial must report zero or one. Adding the full-input event noise to the $3/16$ excess gives an absolute risk of $3/8$, worse than the blind forecast of $1/2$ whose risk is $1/4$. That blind display would fail the sampling test. Even a single query can exact a price. Three equiprobable preparations with $q\in\{0,1/4,1\}$ give classical excesses of $1/96$, $1/32$ and $1/16$ in the three columns.

For two half-visible inputs, the square qubit code has Bloch components of magnitude $1/\sqrt2$ along the two query axes. Using its sharp outcome directly as the sample gives $F_{\mathrm{raw}}=(5-\sqrt2)/4\simeq0.896447$. Independently flipping that sign with probability $(1-1/\sqrt2)/2$ brings its sampling amplitude down to $1/2$ and gives $F=1$. The forecast uses the retained sharp outcome to attain $1/32$. The common dial in Table 1 commits its number to both uses, at a cost that varies with the tolerated sampling error (Fig. 2 and Supplementary Information, sections S3–S6).

![The cost of a common probability report](figures/common_dial_en.png)

**Fig. 2. The cost of using one probability for sampling and forecasting.** **a**, Minimum worst-query Brier excess for a classical bit and a qubit at visibilities $(4/5,1/5)$. Each protocol optimizes its writer separately. **b**, Two half-visible inputs, one classical bit. The common-dial curve meets the separate-readout optimum at worst-cell tolerance $\eta=1/8$. Open circles are six linear-program solutions using 17 allowed display values. **c**, For $n=3,5,7,9$ fair inputs, each point uses that dimension’s largest exactly simulable common visibility. The dotted line marks the limiting common-dial excess of $1/4$ as odd $n$ increases. All values are model predictions.

**Box 1. Two tests of a single probability**

> Fix $J=j$, write $q=q_j(U)$ and take all expectations on that query. Exact sampling requires $\mathbb E[D\mid U]=q$. Reliability against the external event requires $\mathbb E[B\mid D]=D$, hence $\mathbb E[q\mid D]=D$ under fresh event noise. The first identity gives $\mathbb E[qD]=\mathbb E[q^2]$ and the second gives $\mathbb E[qD]=\mathbb E[D^2]$. Thus $D=q$ almost surely. This bounded-variable argument applies the result on unbiased Bayes estimates [20,21].
>
> Allow the displayed number to take any real value in the unit interval, including values with positive probability. Measure reliability by $\delta_j=\operatorname*{ess\,sup}_{D\mid J=j}|\mathbb E[B\mid D,J=j]-D|$ under the law of its displayed values. For two half-visible queries and one classical bit, the smallest worst-query tolerance at sampling error at most $\eta=1-F$ is $(1/4-2\eta)_+$. A trial identifier joins the two tests. Group by preparation to check sampling, and by displayed value to check reliability against the actual event. A finite display permits a check at every occupied value. Binning a continuous display measures the mean residual in each bin and can conceal discrepancies within it.

## Schrödinger’s cat and the record before the box is opened

In Schrödinger’s thought experiment the fate of a cat is coupled to a microscopic event [22]. Suppose the meter has already moved and ten registers have copied its pointer. A reader can consult a calibrated register for the branch indication. To test whether the meter agrees with the cat, someone must compare the two readings on the same calibration trials. Two meters can each point left half the time and still have opposite correlations with the cat. A third question is whether the preparation that produced these readings retained a relative phase.

Treat the cat and trigger as one system. Write $|A\rangle,|D\rangle$ for its orthogonal branches, $|m_A\rangle,|m_D\rangle$ for orthogonal meter states and $|e_A\rangle,|e_D\rangle$ for normalized environmental marks. Set $|a\rangle=|A,m_A,e_A\rangle$ and $|d\rangle=|D,m_D,e_D\rangle$. Compare two preparations with equal priors. One has a calibrated phase $\phi$. Randomising that phase in the other gives the equal incoherent mixture on the two-branch logical subspace. Their states are

$$
|\Psi_\phi\rangle=(|a\rangle+e^{i\phi}|d\rangle)/\sqrt2,\qquad
\omega_{\mathrm{mix}}=(|a\rangle\langle a|+|d\rangle\langle d|)/2.
$$

Both give the same fair pointer readings, and ten faithful copies always agree. In a separate calibration ensemble of two equiprobable branch preparations, one pointer conveys **one bit** about the known branch label. In the coherent-versus-mixed ensemble, that pointer conveys **zero bits** about the referee’s procedure label. The branch label belongs to the calibration ensemble. A claim that one branch has been uniquely realized for the entire box requires further dynamics or an interpretive premise. Conditioning a state on a reading already takes that outcome as given [23,24].

How far must the reader reach to test for phase? Put $g=|\langle e_A|e_D\rangle|$ and use the trace distance $D_{\mathrm{tr}}(\rho,\sigma)=\|\rho-\sigma\|_1/2$. It is zero at the meter alone. Tracing out the environment leaves the cat–meter off-diagonal coefficient $e^{-i\phi}\langle e_D|e_A\rangle/2$ multiplying $|A,m_A\rangle\langle D,m_D|$. The difference from the mixture has eigenvalues $\pm g/2$, hence distance $g/2$. Coherent control of the full specified state gives distance $1/2$. Each uncollected, perfectly distinguishable pointer copy contributes zero overlap to the effective environment. The full-box port gives the reader a calibrated phase reference and coherent control of the cat, meter and all environmental marks, including any pointer copies, before irreversible readout. The referee’s label, phase-randomisation key and any purifying reference remain outside the interface. Equal-prior single-trial success at the three ports is $1/2$, $1/2+g/4$ and $3/4$, respectively (Fig. 3a). The global observable $e^{-i\phi}|a\rangle\langle d|+e^{i\phi}|d\rangle\langle a|$ has expectation one on the coherent state and zero on the mixture. Repeated preparations distinguish those expectations. A different test compares balanced pure preparations of known phases $\phi$ and $\phi+\pi$. These states are orthogonal and distinguishable with certainty under full coherent control.

What can a reader learn from a single environmental fragment? For two equiprobable pure marks of overlap $g_i$, the Helstrom bound gives branch success $(1+\sqrt{1-g_i^2})/2$ [25]. Orthogonal marks identify the branch with certainty. For the balanced coherent preparation with every other mark under coherent control, a nonorthogonal pair with $0<g_i<1$ supplies partial branch evidence and leaves phase contrast accessible on the complement. Identical marks supply no branch evidence. For nondemolition product monitoring, quantum models relate fragment access to pointer discrimination and residual coherence [26]. Orthogonal pointer states can be copied. A family of states can be broadcast perfectly by one channel precisely when its members commute pairwise [27]. Which other systems a reader retains matters even for measurements on a single qubit. Without quantum side information the measurement entropies on orthogonal Pauli axes obey $H(X)+H(Z)\ge1$ bit. With quantum memory $Q$, $H(X\mid Q)+H(Z\mid Q)\ge1+S(L\mid Q)$, where $L$ is the measured qubit and $S$ is conditional von Neumann entropy. A Bell pair brings the lower bound to zero [28].

Suppose the two branches have weights $p,1-p$, their conditional marks are pure products with overlaps $g_i$, and a factor $|\kappa|\le1$ attenuates coherence. Given cat, meter and a subset $K$ of the marks, the distance from the dephased control is $D_K=|\kappa|\sqrt{p(1-p)}\prod_{i\notin K}g_i$. Ideal coherent reversal and balanced recombination give fringe visibility $2D_K$. For balanced pure branches with three overlaps of $0.7$, recovering zero, one, two or three marks gives contrasts $0.343,0.49,0.7,1$. At equal retrieval cost, taking back the smallest overlaps first maximizes the remaining visibility. An inaccessible orthogonal copy removes the local fringe altogether. **By writing an independent mark, an observer can give another reader evidence of the branch and change how much of the box a later interference test must command.** Mechanical oscillator cat states [29] and matter-wave interference of nanoparticles [30] provide two experimental examples of coherence detection.

Correlated marks can change which recovery suffices. For general pure environmental branch states, the product in $D_K$ is replaced by the trace norm of $\operatorname{Tr}_{\bar K}|e_A\rangle\langle e_D|$, where $\bar K$ denotes the inaccessible marks. Take two registers in the conditional Bell states $|\Phi^\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2$. Both one-register marginals are $I/2$ and the two global marks are orthogonal. With neither mark the interference vanishes. Recover **one** mark along with cat and meter and the cross operator is $Z/2$, where $Z$ acts on the recovered mark and the trace norm is one. Joint coherent control of those three systems already recovers the full balanced-state discrimination distance $1/2$. Supplementary Information (section S8) gives the general expression. Environment-assisted coherence recovery has been related to the trace norm of this cross operator [31]. The Bell example distinguishes what a fragment says about a branch from what it allows a reader to recover. Redundant records of earlier events raise a further question about consistency across times [32].

## Two questions left to the next observer of the box

An encoded qubit can put the choice of question in the reader’s hands. Let $|0_L\rangle,|1_L\rangle$ denote the two accessible cat–meter branches, with branch axis $Z_L$ and calibrated phase axis $X_L$. A referee chooses fairly between two tasks and fairly between the two labels within the chosen task. In the branch task the preparations are $|0_L\rangle$ and $|1_L\rangle$. In the history task they are $(I+sgX_L)/2$ and $I/2$, and the label identifies which procedure was used. Both tasks receive an independent, fair tag $s=\pm1$. It sets the sign of the coherent preparation and has no effect on the branch preparations. The referee withholds both task and tag until the early record is locked. Averaged over the tag, each task presents the same marginal state $I/2$. Every trial counts. If the tag stays hidden even at decoding, the history labels have identical averaged states.

The early reader makes one fixed measurement, keeps only its complete classical transcript of unrestricted length and gives up the qubit. There is no other input-dependent channel. The late reader keeps the qubit and measures $Z_L$ or $sX_L$ after the announcement. Write $b=2P_{\mathrm{guess}}-1$ for guessing bias. For $g>0$, the two early biases satisfy

$$
b_Z^2+(2b_H/g)^2\le1.
$$

The ellipse holds for every early measurement, including a public lottery over instruments and a measurement with a continuous outcome (S9). A tilted measurement $\cos\theta\,Z_L+\sin\theta\,X_L$ attains its upper arc as $\theta$ ranges from zero to $\pi/2$. The late reader can attain $(1,g/2)$ by choosing the axis after disclosure. At $g=0$ the two procedure labels give identical states. Path–phase complementarity and entropic uncertainty quantify related constraints [33,34]. Here the question is which decision a stored measurement outcome still permits after the task is disclosed [35].

At $g=1/2$, the best equally weighted mean success of any early measurement is $1/2+\sqrt{1+g^2/4}/4\simeq0.757694$. Late choice gives $3/4+g/8=0.8125$. On the history task, the two outcomes of $sX_L$ give posterior probabilities $3/5$ and $1/3$ for the coherent preparation. Relative to the fair prior, the expected Brier loss falls by $1/60$ and log loss by $0.048795$ bits. These are gains over a prior. Table 1 measured excess over full input.

Readers who report probabilities may choose a different instrument. Its Brier gain is the reduction in mean squared loss relative to the blind forecast. On each task, divide that gain by the gain of the best measurement for that task alone. The two normalized gains of an early instrument sum to at most one (Fig. 3b). A lottery between the sharp branch and phase measurements attains the line if it retains the axis and the outcome. Joint approximation of incompatible observables also produces precision trade-offs in parameter estimation [36]. In the present game the target is the referee’s label. For $g=1$, a $45^\circ$ instrument guesses both labels more accurately than an equal axis lottery. Their branch Brier gains are both $1/8$. For the procedure label the tilted instrument gains $1/28$, the lottery $1/24$. Separate preparations for the two instruments would let their decisions and probabilities be scored against the referee’s label on each instrument’s own trials, testing the predicted difference $1/168$ (section S9).

The choice of when to measure has a physical cost. Storage noise gives a second test. With $g>0$ independently calibrated, let only the late memory undergo uniform depolarisation, shrinking its Bloch vector by $0\le\gamma\le1$. The late guessing biases become $(\gamma,\gamma g/2)$. They cross the early arc when $\gamma>1/\sqrt2$. Beating the best early **mean** success instead requires $\gamma>\sqrt{1+g^2/4}/(1+g/2)$, about $0.82462$ at $g=1/2$. Between the two thresholds the individual biases can establish a late-choice advantage that their mean misses. A prespecified weighted score $b_Z+2b_H/g$ has early maximum $\sqrt2$ and late value $2\gamma$, so it detects the lower threshold as well. Simultaneous intervals on both biases, with uncertainty in the overlap calibration carried through, would test that prediction.

The reader can also intervene in the writing route itself. Device A applies a calibrated, real controlled rotation to a blank mark $R_\phi$, and device B applies the same rotation to a blank $E_\phi$. The principal system alone undergoes the same dephasing in both cases. At mark overlap $g=1/2$, use balanced inputs with opposite phase signs. Direct reading, undoing the $R_\phi$ write and undoing the $E_\phi$ write give contrasts $(0.50,1,0.25)$ for A and $(0.50,0.25,1)$ for B (Fig. 3c). The wrong inverse creates a second mark, multiplying $g$ by $g$. If A is used on a fraction $\lambda$ of trials and the readout arm is assigned independently of the route, the difference of the two reversal contrasts is $(2\lambda-1)(1-g^2)$. With equal route priors, undo the $R_\phi$ write, measure and lock only the principal logical $X_L$ outcome, and keep both marks unavailable for readout. Only then reveal the independent fair input phase sign. The best route decision from that transcript succeeds with probability $11/16$. Before disclosure the locked outcome alone is a fair coin for either route. A reader who keeps the qubit and both marks until disclosure faces two pure route states with overlap $(1+g^2)/2=5/8$ and can attain $(1+\sqrt{1-(5/8)^2})/2\simeq0.890312$. This comparison changes access to the marks as well as the time of measurement. Coherent control can reveal features of a channel’s implementation [37]. **Here the observer chooses a reversal that leaves a measurable trace of which device wrote the mark.**

![Branch, procedure and writing-route information in the cat box](figures/cat_information.png)

**Fig. 3. Which distinctions survive in the cat box?** **a**, Coherent preparation versus the equal incoherent mixture. Trace distance for the meter alone, the cat and meter, and the full box is $0$, $g/2$ and $1/2$, respectively, for environmental mark overlap $g$. **b**, At $g=1/2$, the branch and procedure axes show performance divided by the respective single-task optimum for each score. The arc bounds early guessing biases (shading), the dashed line bounds early Brier gains, and the open diamond gives late choice for both scores. **c**, At the same overlap, phase contrasts on the principal system for a direct read, reversal on R and reversal on E, in that order. Both marks are unavailable for readout. The offsets distinguish symbols within a category. All panels are model predictions.

### Which record can a second observer check?

Give two readers faithful copies of the same pointer. In Timpson’s terms, the copies are physical instances of one information type [38]. The writing paths explain how those particular copies came to agree. Relational quantum mechanics treats the value established in an interaction as relative to the participating systems [39]. The paired branch–meter test asks when a third system can acquire a record of that relation. Quantum Darwinism explains how access widens as different readers intercept environmental fragments carrying the same pointer distinction [40,41]. They can agree about the pointer even when none controls the marks needed for a phase test.

Now give one reader the choice of reversing a write before reading. Wheeler’s participatory account directs attention to the apparatus that makes a particular question answerable [42]. Here the inverse gate changes what the reader can learn about the past coupling. QBism puts the agent’s action and expectations at the centre of a quantum probability assignment. The two posteriors for the procedure label express different expectations after the two possible phase readings [43]. On the physical account proposed here, the meter can already have written its record before any agent assigns those probabilities. A second copy lets another reader learn what the first pointer said. A second acquisition can reveal an error shared by every copy. Which operation the next observer can perform determines what kind of agreement counts as evidence.

## What does a thermal probe learn?

A thermal probe gives the writing operation an energy scale. Clamp an equiprobable source spin $s=\pm1$ and let a probe $x=\pm1$ equilibrate in a bath at temperature $T$. Write $J_{\mathrm{c}}$ for the coupling energy, so $H_s(x)=-J_{\mathrm{c}}sx$ and $\beta=1/(k_{\mathrm{B}}T)$. Then $P(x\mid s)=e^{\beta J_{\mathrm{c}}sx}/[2\cosh(\beta J_{\mathrm{c}})]$. Reading $x$ gives natural-log posterior odds $2\beta J_{\mathrm{c}}x$ for the positive source spin. The correlation is $v=\tanh(\beta J_{\mathrm{c}})$. At $\beta J_{\mathrm{c}}=(\ln3)/2$, the probe implements the half-visible channel. Its mutual information with the source is $1-h_2((1+v)/2)$ bits, or about $0.18872$ bits here. In the conditional forecast comparison, the coordinate lottery loses half that information because it misses the requested bit on half the trials. For a canonical microstate, $-\ln\pi_i=\beta E_i+\ln Z_{\mathrm{th}}$, with partition function $Z_{\mathrm{th}}$. The energy sets the odds. If both spins are free and there is no field, their equilibrium joint law is symmetric under exchange. **Clamping one spin, freezing the other and separating them gives the correlation a direction and the reader a record of a particular encounter** [44]. The relaxation time additionally requires a dynamical model, such as a specified spin-flip process [45].

Consider resetting a classical register that holds the referee’s actual event $B$. Let $Z=(M,R,J)$ be the accessible side information. The register has degenerate logical states. Both protocols restore its initial Hamiltonian. The logical sectors have equal free energies and are decoupled from the other registers at the two endpoints. The bath starts in equilibrium, independently of the registers. The controller can read and preserve the classical side information and tailor a quasistatic isothermal protocol to it. In the reversible limit the infimum of mean input work is $k_{\mathrm{B}}T\ln2\,H(B\mid Z)$, with entropy in bits (Supplementary Information, section S10). Giving the controller $U$ as well reduces that infimum by $k_{\mathrm{B}}T\ln2\,I(B;U\mid Z)$. This is the optimal excess log loss in bits converted to work. In the half-visible lottery it amounts to $0.065406\,k_{\mathrm{B}}T$. A replacement sample $Y$ produced by the reader can match every conditional event law, yet $Y$ is independent of $U$ given $Z$. For resetting that sample, learning $U$ saves no additional work. Which register was actually written matters even when the frequencies match [46,47,48,49,50].

Now give the controller the same side information $Z$ in both protocols and change which bit is erased. Exact sampling gives $H(B\mid U,J)=H(Y\mid U,J)$. With the external event drawn from $U,J$ and the replacement drawn from $Z$, the chain rule yields

$$
H(B\mid Z)-H(Y\mid Z)=I(B;U\mid Z)+I(Y;Z\mid U,J).
$$

In the fair coordinate lottery these conditional entropies are $0.90563906$ and $0.50000000$ bit. Of the difference, $0.09436094$ bit is information about the external event still available from the source, and $0.31127812$ bit is information the record supplies about the generated sample even at fixed preparation and query. Under the same reversible controls, resetting the event therefore requires $0.40563906\,k_{\mathrm B}T\ln2$ more mean work than resetting the sample. The reader helped select the sample it will erase. Its choice of coordinate predicts the sample even after the source is specified. Access to correlations likewise changes the work available under local control [51].

Preparing the bath and probe, coupling and uncoupling them, and restoring the controller all enter a full-cycle account. Take $W_{\mathrm{in}}$ positive for work done on the device and $Q_{\mathrm{in}}$ positive for heat absorbed by it. The first law then reads $\Delta E=W_{\mathrm{in}}+Q_{\mathrm{in}}$. A drive isolated from the readout can change the work while leaving the probe’s response law intact. One must measure drive work or measure heat and the change of internal energy. On a closed cycle $\Delta E=0$ and $W_{\mathrm{in}}=-Q_{\mathrm{in}}$.

Single-molecule fluorescence experiments have measured conformational dynamics in adenylate kinase [52]. The state predictive information bottleneck uses a chosen future state to learn a compressed representation of a trajectory [53]. A different experiment would seal an early photon record, disclose the time window later and score a forecast against the fluorescence event on that same held-out trajectory. Shuffling conformational frames can preserve an ensemble distribution while breaking the temporal pairing [54]. To attribute one scored event to a molecule, the trial identifier and acquisition time must lead back to that molecule’s record.

What is the physical nature of information? We start with a distinction that one system can register in another. Exposure gives a plate its history. A pointer gives another reader access to a branch indication. Recovering an environmental mark on a fresh preparation can make phase detectable. Now suppose a plate suggests that a star brightened last night. A scratch at the star’s position would be copied as faithfully as light from the star. **The exposure log can establish which night the plate records. Light collected independently that night can test whether the star itself brightened.**

## Version and preparation note

The earlier alphaXiv essay introduced the record proposal and the two-bit example [55]. This version gives the joint finite-writer bounds, the common-dial costs and the cat-box tests with specified readout ports. The figures show analytical predictions or calculations from the stated models.

## Author contributions and AI use

Chuanyang Liu proposed the central ideas, key insights and formulas, conceived the principal experimental designs and their rationale, and devised the structure of the paper. GPT-6.2 Astra wrote the full manuscript, performed the detailed calculations, polished the text, formatted the manuscript and carried out the final reference checks.

## Supporting derivations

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

The optimum is $\mathbb E[q\mid Z,j]$. For a single classical record available on every query, all optimal excesses vanish exactly when $Q(U)=(q_j(U))_j$ is a function of that record almost surely. With finitely many queries one can intersect their probability-one sets. The one-shot, fixed-length, zero-excess message alphabet must distinguish the distinct vectors $Q(u)$ on the support. Sending the vector's class label suffices. Exact sampling of a target channel only asks for a stochastic postprocessing of the record. Equivalence for *all* decisions about the source is the stronger comparison of experiments studied by Blackwell [18].

The optimal logarithmic risk in bits is $H_2(B\mid Z,J=j)$. Adding $U$ reduces it to $H_2(B\mid U,J=j)$. The reduction is $I_2(B{:}U\mid Z,J=j)$. We write $I_2(V{:}W\mid H)$ for conditional mutual information in bits and $h_2$ for the binary entropy. Brier and logarithmic scores elicit the same conditional probability while assigning different costs to losing it [12].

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

For sufficiency, publicly draw $f$ and a uniform sign vector $r$. Write the message for $r\odot s$, where $\odot$ means coordinatewise multiplication. Decode a most likely sign in the masked coordinates and multiply it by $r_j$. For fixed $s$, the vector $t=r\odot s$ is uniform and $r_j=s_jt_j$. The conditional mean of the decoded sign is therefore $s_j\sum_f\lambda_f C_j(f)$ in **every** cell. Independent flips reduce its amplitude to $\min(v_j,\sum_f\lambda_f C_j(f))$. The forecast uses the posterior given the same public table, mask and message. Its second moment averages to $\sum_f\lambda_f A_j(f)$. This realizes both inequalities. The public mask is part of the shared-randomness random access code [13].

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

**Exact identification.** Exact sampling gives $\mathbb E[D\mid U,j]=q$. With independent event noise, exact reliability gives $\mathbb E[q\mid D,j]=D$. Multiply the first identity by $q$ and the second by $D$ and average. Then $\mathbb E(qD)=\mathbb E q^2=\mathbb E D^2$, hence $D=q$ almost surely. Conversely this display passes both tests. Bickel and Mallows treat precisely the two reverse conditional means. Bickel and Blackwell's earlier decision-theoretic result concerns unbiased Bayes estimators and zero Bayes risk under its loss and regularity conditions. Here the bounded probabilities permit the square-integrable proof above [20,21].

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

Measuring the spectral projections of $\Lambda_j$ gives equality, since the posterior sign mean then equals the measured eigenvalue on each occupied eigenspace. The inverse matrix has largest eigenvalue $1/(1-\lVert\boldsymbol\mu\rVert^2)$. Componentwise Bessel gives $\sum_j\lVert\boldsymbol b_j\rVert^2\le\mathbb E\lVert\boldsymbol r_s\rVert^2-\lVert\boldsymbol\mu\rVert^2\le1-\lVert\boldsymbol\mu\rVert^2$. If the mean state is pure, all the states in that ensemble are identical and every budget is zero. Hence $a_j=\mathbb E_R a_j^{(R)}$ satisfies $\sum_j a_j\le1$ for any number of coordinates. The argument bounds even a different POVM for each query and purpose. The SLD inequality has its origin in quantum estimation, and Bayesian quantum estimation also optimizes a quadratic cost [25,56,57].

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

**Four queries at $v=1/2$.** For $n\ge4$ the share inequalities are necessary. At four coordinates the share test admits $a_j=1/4$ and $F=1$, a point excluded by the converse below. The following construction and converse give an interval for the actual maximum. Use the four read axes $(X,X,Y,Z)$ with unit vectors $\boldsymbol d_i$, and encode along $\sum_i s_i\boldsymbol d_i$ normalized to unit length. Publicly permute the coordinates and use the reversible input mask of S2. For the two repeated-axis roles the sharp correlations are $u=1/\sqrt6$. For the other two roles they are $t=(1/\sqrt6+1/\sqrt2)/2$. This average is over the two equally likely cases of agreeing and opposing repeated signs. Sign inversion of the entire input makes the mean state maximally mixed. The posterior sign magnitudes for the four roles are therefore $u,u,t,t$. The mask makes the cellwise amplitude $c=(u+t)/2=(\sqrt6+\sqrt2)/8$ uniform. The forecaster knows the permutation and retains $A=(u^2+t^2)/2$. The achieved separate point is $F=3/4+c/2\simeq0.99148146$ and $\rho=(1-A)/16\simeq0.04757278$. Its hard sign readout is the four-bit construction of Ambainis and colleagues [13].

For the converse every binary decoded qubit observable has sign mean $b_j+\boldsymbol d_j\cdot\boldsymbol r_s$ with $\lVert\boldsymbol d_j\rVert\le1$. The offsets drop out against fair signs. The mean correlation over four queries is at most $\mathbb EW/4$, where $W=\lVert\sum_j s_j\boldsymbol d_j\rVert$. Separate convexity of $\mathbb E W$ allows the maximum over the unit balls to be taken on four unit spheres. Then $\mathbb EW^2=4$ and orthogonality of distinct sign-pair products gives

$$
\operatorname{Var}(W^2)=4\sum_{i<j}(\boldsymbol d_i\cdot\boldsymbol d_j)^2\ge8/3.
$$

Indeed $S=\sum_j\boldsymbol d_j\boldsymbol d_j^{\mathsf T}$ has $\operatorname{Tr}S^2\ge(\operatorname{Tr}S)^2/3=16/3$. Also $W\le4$, so $\operatorname{Var}(W^2)\le36\mathbb E(W-2)^2=144(2-\mathbb EW)$. Thus the mean correlation is at most $107/216$, seed mixtures included. Each cell has correlation at least $1/2-2\eta$ if the target is met to tolerance $\eta$. Together the bounds give

$$
\tfrac34+\frac{\sqrt6+\sqrt2}{16}\ \le F_{\max}\le\frac{431}{432}\simeq0.99768519.
$$

The lower endpoint includes the forecast cost above. The upper endpoint bounds sampling alone. For a classical bit the maximal common hard amplitude at four coordinates is $3/8$ (S6), giving $F_{\max}=15/16$ for this target. Suzuki's rigidity theorem fixes a strategy attaining optimal average hard-readout bias in an $(n,n-1)$ quantum random access code of dimension at most $2^{n-1}$ up to a single label-preserving unitary. Its $n=2$ case bears on the optimal two-to-one hard-decision code. The four-to-one interval here has dimension two, and the asymmetric objective also scores a forecast and cellwise simulation. Those hypotheses and objectives give distinct optimization problems [58].

## S6. Saturation of the finite one-bit sampling bound

For equal visibilities define $c_n=\mathbb E\lvert\sum_j s_j\rvert/n$. For every binary writer the formula $C_j=\lvert\mathbb E(s_j f)\rvert$ from S2 gives

$$
\sum_j C_j=\max_{\xi_j\in\{-1,1\}}\mathbb E\!\left[f(s)\sum_j\xi_js_j\right]\le n c_n.
$$

Choose signs aligning the correlations. Equality requires $f(s)=\operatorname{sgn}(\sum_j\xi_j s_j)$ at every input where the sum is nonzero. At exact sampling with $v=c_n$ every query requires average correlation at least $c_n$. Consequently every positive-weight public table saturates the sum and every query exhausts its available mean absolute posterior. This is the extremal majority argument for a one-bit random access code [13].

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

The mixed control is the equal incoherent mixture on the two-branch subspace. The reader has the specified phase reference. The referee keeps the procedure label, any randomization key used to dephase the control and any purifying reference. In a separate calibration ensemble a fair classical branch label can be read perfectly from the pointer. To establish agreement between branch and pointer one measures the pair on calibration trials. On the two procedure labels above the pointer marginals coincide. Pointer copying can preserve an initial writing error along with the recorded value. The cat example extends Schrödinger’s thought experiment [22]. Path information and fringe visibility have a separate quantitative comparison in interferometry [33].

**Trace norm and phase convention.** For a difference of two states $\Delta$, let $D_{\mathrm{tr}}=\lVert\Delta\rVert_1/2$. With equal priors, maximizing the probability of correct classification amounts to projecting onto the positive eigenspace of $\Delta$. Since $\operatorname{Tr}\Delta=0$, this gives $P_{\mathrm{guess}}=(1+D_{\mathrm{tr}})/2$. In the global branch basis $\Delta$ has only the off-diagonal entries $e^{-i\phi}/2$ and $e^{i\phi}/2$. In particular the matched observable is

$$
O_\phi=e^{-i\phi}\lvert a\rangle\langle d\rvert+e^{i\phi}\lvert d\rangle\langle a\rvert.
$$

It maps $\lvert a\rangle$ to $e^{i\phi}\lvert d\rangle$, hence $O_\phi\lvert\psi_\phi\rangle=\lvert\psi_\phi\rangle$, while $\operatorname{Tr}(O_\phi\omega_{\mathrm{mix}})=0$. Tracing out the marks multiplies the upper off-diagonal by $\langle e_D\mid e_A\rangle$. The surviving block has eigenvalues $\pm g/2$ with $g=\lvert\langle e_D\mid e_A\rangle\rvert$. Tracing out the cat kills this term because its branch states are orthogonal. Thus the pointer, joint cat and pointer, and full box have trace distances $0,g/2,1/2$ and respective single-trial success probabilities $1/2,1/2+g/4,3/4$. Each probability concerns a single draw from the specified labelled ensemble. Repeated preparations estimate the success rate [25].

**Partial access.** Allow branch weights $p,1-p$ and multiply the coherent upper off-diagonal by $\kappa$ with $\lvert\kappa\rvert\le1$, retaining the same diagonal control. Access includes the cat, pointer and a subset $K$ of the marks. Write $C_K=\operatorname{Tr}_{\bar K}(\lvert e_A\rangle\langle e_D\rvert)$. In the two orthogonal logical branches the difference is an off-diagonal operator block with upper element $\alpha C_K$ and lower element its adjoint, where $\alpha=e^{-i\phi}\kappa\sqrt{p(1-p)}$. A singular-value decomposition gives eigenvalue pairs $\pm\lvert\alpha\rvert\sigma_k(C_K)$, so

$$
D_{\mathrm{tr}}(K)=\lvert\kappa\rvert\sqrt{p(1-p)}\,\lVert C_K\rVert_1.
$$

For conditionally pure *product* marks, $C_K$ is a rank-one outer product times the overlaps of the discarded marks. Consequently $\lVert C_K\rVert_1=\prod_{i\notin K}g_i$. Ideal coherent reversal of the retained writes and a balanced interferometer give visibility $2D_{\mathrm{tr}}(K)$. For three marks with overlaps $0.7$ and balanced pure branches, recovering zero through three marks gives visibilities $0.343,0.49,0.7,1$. An inaccessible orthogonal copy suppresses local phase contrast. For a single pure mark with overlap $g_i$ the *branch* label, with equal priors, can be guessed with probability $(1+\sqrt{1-g_i^2})/2$.

The same expression admits an interpretation in terms of what is left outside the port. Write the two pure mark states as coefficient matrices $A,D$, with rows for $K$ and columns for $\bar K$. Then $C_K=AD^\dagger$, and the omitted-system marginals are $(A^\dagger A)^{\mathsf T}$ and $(D^\dagger D)^{\mathsf T}$. Polar decomposition gives $\|AD^\dagger\|_1=\|\sqrt{A^\dagger A}\sqrt{D^\dagger D}\|_1$. Transposition and interchange preserve these singular values. The factor $\|C_K\|_1$ therefore equals the *root fidelity* of the two omitted-system marginals, $\|\sqrt{\rho_{\bar K}^{A}}\sqrt{\rho_{\bar K}^{D}}\|_1$. Its square is the corresponding transition probability [59]. Equal omitted marginals allow the retained systems to recover all of the available contrast. Orthogonal omitted supports remove it.

For correlated marks take $e_A=\Phi^+$ and $e_D=\Phi^-$, where $\lvert\Phi^\pm\rangle=(\lvert00\rangle\pm\lvert11\rangle)/\sqrt2$. Each individual mark has the same branch-conditioned marginal $I/2$. With both marks discarded the cross term is zero. Retaining **either one** and tracing its partner gives $C_K=Z/2$, of trace norm one. Joint access to **cat, pointer and that one mark** therefore already gives the full balanced trace distance $1/2$ to the incoherent control. In this example the product of the calibrated phase observable on the logical system and $Z$ on the retained mark has expectations one and zero. Environment-assisted recovery from a cross coherence operator is treated by Miatto and colleagues [31].

## S9. Two scores for a measurement made before the question

A referee first chooses a task. On the branch task a fair label selects the $+Z$ or $-Z$ state of the logical qubit. On the history task a fair label selects either $(I+sgX)/2$ or $I/2$. An independent fair phase tag $s\in\{-1,1\}$ is present on both tasks and affects only the coherent history state. The overlap $0\le g\le1$ is fixed. The early reader measures once while blind to both task and tag. It retains an unrestricted classical transcript and learns the task and tag only after locking the outcome. It then uses the transcript to infer the branch or procedure label. The late reader retains the qubit until that announcement and chooses its measurement then. The equalities use all trials. Averaging over the hidden tag and label gives $I/2$ on each task. This is a measurement with postmeasurement information [35].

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

For equal route priors apply just the $R$ inverse, measure logical $X$, discard both marks and lock outcome $z$. Then disclose $s$. The entire decision transcript is $(z,s)$. The statistic $sz$ equals $+1$ with probability 1 on the $R$ route and $(1+g^2)/2$ on the $E$ route. The best single-trial route decision therefore succeeds with probability $1/2+(1-g^2)/4=11/16$ at $g=1/2$. If instead the full joint quantum state survives until $s$ is known, the candidate pure states have overlap $(1+g^2)/2$ before or after their common inverse. The Helstrom success then equals $(1+\sqrt{1-[(1+g^2)/2]^2})/2$, about $0.890312$ at the same overlap. The intervention, output registers and announcement time specify the operational meaning of each number [25].

## S10. A thermal writer and the work of resetting a physical bit

Clamp a fair sign $s$ and equilibrate a probe sign $x$ with Hamiltonian $H_s(x)=-Jsx$ in a single thermal bath at positive temperature $T$. With $\beta=1/(k_{\mathrm{B}}T)$ the canonical law and resulting posterior are

$$
\Pr(x\mid s)=\frac{e^{\beta Jsx}}{2\cosh(\beta J)},\qquad
\mathbb E(sx)=\tanh(\beta J)=v,\qquad
\ln\frac{\Pr(s=1\mid x)}{\Pr(s=-1\mid x)}=2\beta Jx.
$$

Thus $I_2(s{:}x)=1-h_2((1+v)/2)$ bit. At $\beta J=(\ln3)/2$ this gives $0.18872188$ bit. The microstate weights decay exponentially with energy. Energy marginals include the degeneracy of each level. Clamping, relaxation, freezing and disconnection specify which system writes the mark [44].

**Reset protocol.** The binary register to be erased contains the actual event $B$. The controller can read classical side information $H$, condition its protocol on $H$ and return $H$ intact. The bath initially has its equilibrium distribution independently of the registers. The logical sectors have equal free energies, their common free-energy level is the same at the two endpoints, and they are decoupled from $H$ there. Internal degrees of freedom are in conditional thermal equilibrium, or are represented by degenerate logical levels. Work is positive when supplied to the register. For a reset to a fixed blank state in the reversible limit,

$$
W_{\mathrm{in}}^*(H)=k_{\mathrm{B}}T\ln2\,H_2(B\mid H).
$$

For fixed $h$ the endpoint nonequilibrium free energy increases by $-k_{\mathrm{B}}T\sum_b p_h(b)\ln p_h(b)$, where $p_h(b)=\Pr(B=b\mid h)$. The isothermal work inequality gives the lower bound. To attain the infimum, start with degenerate energies zero and quench to $E_h(b)=-k_{\mathrm{B}}T\ln p_h(b)$. The initial conditional distribution is now Gibbs with partition function one. Quasistatically transfer its probability to the blank state along spectra with partition function one. The equilibrium free energy stays constant in this step. Isolate the empty sector and restore the original energies. The quench supplies the stated entropy cost. Perfect emptying and initially vanishing probabilities are limiting cases. Averaging over the retained $h$ gives the formula [46,47,49].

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

## References

1. Spekkens, R. W. Contextuality for preparations, transformations, and unsharp measurements. *Physical Review A* **71**(5), 052108 (2005). [DOI](<https://doi.org/10.1103/PhysRevA.71.052108>)
2. Deutsch, D. & Marletto, C. Constructor theory of information. *Proceedings of the Royal Society A: Mathematical, Physical and Engineering Sciences* **471**(2174), 20140540 (2015). [DOI](<https://doi.org/10.1098/rspa.2014.0540>)
3. Cleland, C. E. Prediction and Explanation in Historical Natural Science. *The British Journal for the Philosophy of Science* **62**(3), 551–582 (2011). [DOI](<https://doi.org/10.1093/bjps/axq024>)
4. Reinhard, F. Direct and Circumstantial Traces. *Philosophy of Science* **92**(5), 1477–1487 (2025). [DOI](<https://doi.org/10.1017/psa.2025.10124>)
5. Shannon, C. E. A Mathematical Theory of Communication. *Bell System Technical Journal* **27**(3), 379–423 (1948). [DOI](<https://doi.org/10.1002/j.1538-7305.1948.tb01338.x>)
6. Rosas, F. E., Mediano, P. A. M., Luppi, A. I., Boyd, A. B., Berta, M., Jensen, H. J., Gastpar, M. & Carroll, S. M. Four faces of information in natural systems. *Nature Reviews Physics* **8**(10), 654–666 (2026). [DOI](<https://doi.org/10.1038/s42254-026-00971-4>)
7. Khinchin, A. I. *Mathematical Foundations of Information Theory*. Translated by R. A. Silverman & M. D. Friedman (Dover Publications, 1957). [Source](<https://store.doverpublications.com/products/9780486604343>)
8. Rényi, A. On measures of entropy and information. In *Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability*, vol. I, *Contributions to the Theory of Statistics* (ed. Neyman, J.), 547–561 (University of California Press, 1961). [Source](<https://digicoll.lib.berkeley.edu/record/112906?ln=en>)
9. Shannon, C. E. A Mathematical Theory of Communication. *Bell System Technical Journal* **27**(4), 623–656 (1948). [DOI](<https://doi.org/10.1002/j.1538-7305.1948.tb00917.x>)
10. Shannon, C. E. Coding theorems for a discrete source with a fidelity criterion. In *Claude Elwood Shannon: Collected Papers* (eds Sloane, N. J. A. & Wyner, A. D.), 325–350 (IEEE Press, 1993). Originally published in *IRE International Convention Record* **7**, part 4, 142–163 (1959). [DOI](<https://doi.org/10.1109/9780470544242.ch21>)
11. Kolmogorov, A. N. Three approaches to the definition of the concept “quantity of information”. *Problemy Peredachi Informatsii* **1**(1), 3–11 (1965) (in Russian). [Source](<https://www.mathnet.ru/eng/ppi68>)
12. Gneiting, T. & Raftery, A. E. Strictly Proper Scoring Rules, Prediction, and Estimation. *Journal of the American Statistical Association* **102**(477), 359–378 (2007). [DOI](<https://doi.org/10.1198/016214506000001437>)
13. Ambainis, A., Leung, D., Mancinska, L. & Ozols, M. Quantum random access codes with shared randomness. *arXiv*, 0810.2937 (2008), version 3 (2009). [arXiv](<https://arxiv.org/abs/0810.2937>)
14. Cuff, P. Distributed Channel Synthesis. *IEEE Transactions on Information Theory* **59**(11), 7071–7096 (2013). [DOI](<https://doi.org/10.1109/TIT.2013.2279330>)
15. Raginsky, M. Learning joint quantizers for reconstruction and prediction. In *2013 IEEE Information Theory Workshop (ITW)*, 1–5 (IEEE, 2013). [DOI](<https://doi.org/10.1109/ITW.2013.6691290>)
16. Zhang, G., Qian, J., Chen, J. & Khisti, A. Universal Rate-Distortion-Perception Representations for Lossy Compression. *IEEE Transactions on Information Theory* **71**, 8633–8653 (2025). [DOI](<https://doi.org/10.1109/TIT.2025.3584291>)
17. Banerjee, P. K. & Montúfar, G. The Variational Deficiency Bottleneck. In *2020 International Joint Conference on Neural Networks (IJCNN)*, 1–8 (IEEE, 2020). [DOI](<https://doi.org/10.1109/IJCNN48605.2020.9206900>)
18. Blackwell, D. Equivalent Comparisons of Experiments. *The Annals of Mathematical Statistics* **24**(2), 265–272 (1953). [DOI](<https://doi.org/10.1214/aoms/1177729032>)
19. de Heide, R. Statistical reduction before the target is known: two boundary results. *arXiv*, 2609.05286, version 1 (2026). [arXiv](<https://arxiv.org/abs/2609.05286>)
20. Bickel, P. J. & Blackwell, D. A Note on Bayes Estimates. *The Annals of Mathematical Statistics* **38**(6), 1907–1911 (1967). [DOI](<https://doi.org/10.1214/aoms/1177698625>)
21. Bickel, P. J. & Mallows, C. L. A Note on Unbiased Bayes Estimates. *The American Statistician* **42**(2), 132–134 (1988). [DOI](<https://doi.org/10.1080/00031305.1988.10475543>)
22. Schrödinger, E. Die gegenwärtige Situation in der Quantenmechanik. *Die Naturwissenschaften* **23**(48), 807–812 (1935). [DOI](<https://doi.org/10.1007/BF01491891>)
23. Maudlin, T. Three measurement problems. *Topoi* **14**(1), 7–15 (1995). [DOI](<https://doi.org/10.1007/BF00763473>)
24. Schlosshauer, M. Decoherence, the measurement problem, and interpretations of quantum mechanics. *Reviews of Modern Physics* **76**(4), 1267–1305 (2005). [DOI](<https://doi.org/10.1103/RevModPhys.76.1267>)
25. Helstrom, C. W. Quantum detection and estimation theory. *Journal of Statistical Physics* **1**(2), 231–252 (1969). [DOI](<https://doi.org/10.1007/BF01007479>)
26. Gu, J. Hamiltonian thresholds for objective records. *Physical Review A* **114**(2), L020201 (2026). [DOI](<https://doi.org/10.1103/fm9j-m9lh>)
27. Barnum, H., Caves, C. M., Fuchs, C. A., Jozsa, R. & Schumacher, B. Noncommuting Mixed States Cannot Be Broadcast. *Physical Review Letters* **76**(15), 2818–2821 (1996). [DOI](<https://doi.org/10.1103/PhysRevLett.76.2818>)
28. Berta, M., Christandl, M., Colbeck, R., Renes, J. M. & Renner, R. The uncertainty principle in the presence of quantum memory. *Nature Physics* **6**(9), 659–662 (2010). [DOI](<https://doi.org/10.1038/nphys1734>)
29. Bild, M., Fadel, M., Yang, Y., von Lüpke, U., Martin, P., Bruno, A. & Chu, Y. Schrödinger cat states of a 16-microgram mechanical oscillator. *Science* **380**(6642), 274–278 (2023). [DOI](<https://doi.org/10.1126/science.adf7553>)
30. Pedalino, S., Ramírez-Galindo, B. E., Ferstl, R., Hornberger, K., Arndt, M. & Gerlich, S. Probing quantum mechanics with nanoparticle matter-wave interferometry. *Nature* **649**(8098), 866–870 (2026). [DOI](<https://doi.org/10.1038/s41586-025-09917-9>)
31. Miatto, F. M., Piché, K., Brougham, T. & Boyd, R. W. Recovering full coherence in a qubit by measuring half of its environment. *Physical Review A* **92**(6), 062331 (2015). [DOI](<https://doi.org/10.1103/PhysRevA.92.062331>)
32. Strasberg, P. Redundant records of the past: unifying quantum Darwinism and decoherent histories. *arXiv*, 2610.09845, version 2 (2026). [arXiv](<https://arxiv.org/abs/2610.09845>)
33. Englert, B.-G. Fringe Visibility and Which-Way Information: An Inequality. *Physical Review Letters* **77**(11), 2154–2157 (1996). [DOI](<https://doi.org/10.1103/PhysRevLett.77.2154>)
34. Coles, P. J., Kaniewski, J. & Wehner, S. Equivalence of wave–particle duality to entropic uncertainty. *Nature Communications* **5**(1), 5814 (2014). [DOI](<https://doi.org/10.1038/ncomms6814>)
35. Carmeli, C., Heinosaari, T. & Toigo, A. State discrimination with postmeasurement information and incompatibility of quantum measurements. *Physical Review A* **98**(1), 012126 (2018). [DOI](<https://doi.org/10.1103/PhysRevA.98.012126>)
36. Chen, H., Wang, L. & Yuan, H. Simultaneous measurement of multiple incompatible observables and tradeoff in multiparameter quantum estimation. *npj Quantum Information* **10**(1), 98 (2024). [DOI](<https://doi.org/10.1038/s41534-024-00894-x>)
37. Abbott, A. A., Wechs, J., Horsman, D., Mhalla, M. & Branciard, C. Communication through coherent control of quantum channels. *Quantum* **4**, 333 (2020). [DOI](<https://doi.org/10.22331/q-2020-09-24-333>)
38. Timpson, C. G. *Quantum Information Theory and the Foundations of Quantum Mechanics*. Oxford University Press (2013). [DOI](<https://doi.org/10.1093/acprof:oso/9780199296460.001.0001>)
39. Rovelli, C. Relational quantum mechanics. *International Journal of Theoretical Physics* **35**(8), 1637–1678 (1996). [DOI](<https://doi.org/10.1007/BF02302261>)
40. Zurek, W. H. Quantum Darwinism. *Nature Physics* **5**(3), 181–188 (2009). [DOI](<https://doi.org/10.1038/nphys1202>)
41. Ollivier, H., Poulin, D. & Zurek, W. H. Environment as a witness: Selective proliferation of information and emergence of objectivity in a quantum universe. *Physical Review A* **72**(4), 042113 (2005). [DOI](<https://doi.org/10.1103/PhysRevA.72.042113>)
42. Wheeler, J. A. Law without law. In *Quantum Theory and Measurement* (eds Wheeler, J. A. & Zurek, W. H.), 182–213 (Princeton University Press, 1983). Volume DOI. [DOI](<https://doi.org/10.1515/9781400854554>)
43. Fuchs, C. A., Mermin, N. D. & Schack, R. An introduction to QBism with an application to the locality of quantum mechanics. *American Journal of Physics* **82**(8), 749–754 (2014). [DOI](<https://doi.org/10.1119/1.4874855>)
44. Jaynes, E. T. Information Theory and Statistical Mechanics. *Physical Review* **106**(4), 620–630 (1957). [DOI](<https://doi.org/10.1103/PhysRev.106.620>)
45. Glauber, R. J. Time-Dependent Statistics of the Ising Model. *Journal of Mathematical Physics* **4**(2), 294–307 (1963). [DOI](<https://doi.org/10.1063/1.1703954>)
46. Landauer, R. Irreversibility and Heat Generation in the Computing Process. *IBM Journal of Research and Development* **5**(3), 183–191 (1961). [DOI](<https://doi.org/10.1147/rd.53.0183>)
47. Sagawa, T. & Ueda, M. Minimal Energy Cost for Thermodynamic Information Processing: Measurement and Information Erasure. *Physical Review Letters* **102**(25), 250602 (2009). [DOI](<https://doi.org/10.1103/PhysRevLett.102.250602>)
48. Sagawa, T. & Ueda, M. Erratum: Minimal Energy Cost for Thermodynamic Information Processing: Measurement and Information Erasure [Phys. Rev. Lett. 102, 250602 (2009)]. *Physical Review Letters* **106**(18), 189901 (2011). [DOI](<https://doi.org/10.1103/PhysRevLett.106.189901>)
49. del Rio, L., Åberg, J., Renner, R., Dahlsten, O. & Vedral, V. The thermodynamic meaning of negative entropy. *Nature* **474**(7349), 61–63 (2011). [DOI](<https://doi.org/10.1038/nature10123>)
50. del Rio, L., Åberg, J., Renner, R., Dahlsten, O. & Vedral, V. The thermodynamic meaning of negative entropy [Addendum]. *Nature* **476**(7361), 476 (2011). [DOI](<https://doi.org/10.1038/nature10395>)
51. Boyd, A. B., Mandal, D. & Crutchfield, J. P. Thermodynamics of Modularity: Structural Costs Beyond the Landauer Bound. *Physical Review X* **8**, 031036 (2018). [DOI](<https://doi.org/10.1103/PhysRevX.8.031036>)
52. Aviram, H. Y., Pirchi, M., Mazal, H., Barak, Y., Riven, I. & Haran, G. Direct observation of ultrafast large-scale dynamics of an enzyme under turnover conditions. *Proceedings of the National Academy of Sciences* **115**(13), 3243–3248 (2018). [DOI](<https://doi.org/10.1073/pnas.1720448115>)
53. Wang, D. & Tiwary, P. State predictive information bottleneck. *The Journal of Chemical Physics* **154**(13), 134111 (2021). [DOI](<https://doi.org/10.1063/5.0038198>)
54. Liu, K., Qian, Q. & Chi, Y. Ensemble tests mask missing dynamics in protein conformational generators. *bioRxiv* preprint, version 1 (4 September 2026). [DOI](<https://doi.org/10.64898/2026.09.02.748111>)
55. Liu, C. Some Thoughts on the Nature of Information: Observer Is the Creator. *alphaXiv*, 4 December 2026. [Source](<https://www.alphaxiv.org/abs/2612.nature-information-observer-creator>)
56. Personick, S. Application of quantum estimation theory to analog communication over quantum channels. *IEEE Transactions on Information Theory* **17**(3), 240–246 (1971). [DOI](<https://doi.org/10.1109/TIT.1971.1054643>)
57. Braunstein, S. L. & Caves, C. M. Statistical distance and the geometry of quantum states. *Physical Review Letters* **72**(22), 3439–3443 (1994). [DOI](<https://doi.org/10.1103/PhysRevLett.72.3439>)
58. Suzuki, T. Exact rigidity of optimal (n, n−1) quantum random access codes. *arXiv*, 2612.05055, version 1 (2026). [arXiv](<https://arxiv.org/abs/2612.05055>)
59. Uhlmann, A. The “transition probability” in the state space of a *-algebra. *Reports on Mathematical Physics* **9**, 273–279 (1976). [DOI](<https://doi.org/10.1016/0034-4877(76)90060-4>)
