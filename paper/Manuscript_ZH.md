# 关于信息物理本质的思考：观察者即创造者

*Some Thoughts on the Nature of Information: The Observer Is the Creator*

Chuanyang Liu^\*^

国防科技大学，中国长沙

\* 通讯作者　Chuanyang Liu · [liuchuanyang13@nudt.edu.cn](mailto:liuchuanyang13@nudt.edu.cn)

## 摘要

信息的物理本质是什么？我们提出，一次相互作用若使另一个系统在接触结束后仍能读出源的某项差异，就创造了一份记录。天文底片可以保留恒星位置的证据，即使单凭图像已认不出是哪一次曝光。在这个意义上，观察者是记录的创造者。对独立的公平输入位，若写读双方共享随机性、问题在写入后才揭晓，我们给出了同一份有限经典记录能同时达到怎样的采样与预报精度的精确边界。读者可以对每种制备复现事件概率，对本轮外部事件的预报却仍会损失证据。在薛定谔的猫模型中，指针副本的分支读数可以全部一致，而相干操控猫箱还能检出副本中没有的相位证据。在经典模型中，真实事件和生成样本与记录的关联不同，即使可逆等温控制条件完全相同，擦除两者所需的平均功也可不同。科学客观性的一项物理基础，在于另一位观察者可以追溯读数的来源，并通过独立观测检验它，进而发现所有忠实副本都会保留的错误。

## 源的差异怎样进入观察者的历史

两条静止刻线，一次曝光就能在底片上留下间距。时间次序属于取证过程。就连接收者的可见状态也可以保持原样。把初值为零的寄存器接到开关上，让它忠实复制开关值。本轮输入若为零，读数仍是零，复制耦合在本轮已经接通。同样的接线遇上另一种制备，便会将它置一。**使接收者成为观察者的是这段经历，以及换一种制备本可在这次相遇中留下的另一种后果。**

把源的制备记作 $u$。接口 $\mathcal I$ 规定可访问的载体、可用的控制和观察时限。该接口上的读出 $r$ 给出分布 $P_r(\cdot\mid u)$。用总变差（TV）衡量两种读数律的差别，其可达上确界为

$$
d_{\mathcal I}(u,u')=\sup_{r\in\mathcal I}\operatorname{TV}\!\left[P_r(\cdot\mid u),P_r(\cdot\mid u')\right].
$$

若对所得读数的经典判决不受限，对等先验的两种备选制备，单轮判别成功率的上确界为 $(1+d_{\mathcal I})/2$。断开源端后再作检验，问的就是载体中留下了多少区别。若让新增端口闲置时仍能照旧读出，扩大接口所得的上确界至少与原来相等。操作等价用制备对测试的响应刻画制备，构造者理论用介质允许的变换刻画介质[1,2]。

三块底片的图样相同。第一块昨夜曝过光，第二块忠实复制了第一块，第三块按一张无关图像印成。原件褪色以后，副本甚至更适合测定星位。假如两种候选来历在所有可用扫描下给出相同的读数律，即使挑选最好的扫描，等先验判别率也只有 $1/2$。能把这块底片和某次曝光联系起来的快门日志，给出了另一条证据。两只由同一脉冲校准的钟还说明，一份记录有时可以为没有直接写过它的对象作证。今天看甲钟可以推断乙钟的读数，当初在两只钟上写入的都是校时脉冲[3,4]。

即使现存图样无法判定来历，那块底片仍有实际的曝光史。

采样时刻也会决定记录的内容。比较两只对称跳变的开关，每个方向的速率分别为 $k$ 和 $4k$。平衡时二者都一半时间亮。在同一只开关上间隔 $t$ 作两次不扰动的读数，两种型号发生读数变化的概率之差为 $(e^{-2kt}-e^{-8kt})/2$。在 $kt=\ln(4)/6$ 处，这个差达到最大值，保留五位小数为 $0.23624$。观察者把第二次曝光和第一次一同留下，便创造了一份关于速率的证据。

## 可以读出的区别怎样以比特计量

两盏灯都以一半概率点亮。一盏复制公平开关，另一盏听从独立的硬币。两灯的输出熵相同，只有接通开关的那盏能改善对开关的预报。物理写入律 $K(m\mid u)$ 把源制备写入记忆状态 $m$，读出律 $V(y\mid m)$ 给出读者取得的结果 $y$。读者只经记忆取得源信息时，两者合成信道 $W(y\mid u)=\sum_m V(y\mid m)K(m\mid u)$。再指定制备律 $\pi(u)$，便有联合分布 $\pi(u)W(y\mid u)$。**观察者选择在何处、何时采样，也就规定了后来可以度量其信息的信道。** 在工程、统计与热力学之间讨论“信息”，先要弄清所用的信道[5,6]。

设连续的惊异度函数对独立事件相加，概率为 $1/2$ 的事件带来一比特惊异度。由 $s(pq)=s(p)+s(q)$ 得 $s(p)=-\log_2p$。按出现概率平均，就有香农熵 $H(Y)=-\sum_y p(y)\log_2p(y)$。分组规则按每组的概率加权组内不确定性[7]。仅要求独立系统可加，也容许其他熵[8]。在以 2 为底的对数损失下，读灯使预报开关的最优期望损失减少 $I(U;Y)=H(U)-H(U\mid Y)$。忠实副本给一比特，噪声灯给零。对每种制备都有正先验概率的有限系综，记 $W_u=W(\cdot\mid u)$ 和 $\bar W=\sum_u\pi(u)W_u$。则 $I(U;Y)=\sum_u\pi(u)D_{\mathrm{KL,2}}(W_u\Vert\bar W)$，是各输出律相对混合分布的散度均值，以比特计。至少两种输出律不同时，它才为正。只从 $Y$ 出发的后处理所保留的信息至多与原来相等。把忠实读数抄十份，合起来关于公平开关仍只有一比特。

想传送读数的读者面临另一个问题。有限信源的 $N$ 次独立同分布抽样用无损二元前缀码，最优平均码长满足 $NH(U)\le L_N^*<NH(U)+1$。对有限离散无记忆信道，等概率消息在无反馈、无输入成本约束且块错误率趋零时，渐近容量为每次使用 $\max_\pi I(U;Y)$ 比特[5,9]。对有限无记忆源，选定单符号失真函数、允许平均失真至多为 $D_0$，率失真函数便是在容许的重构律中最小的 $I(U;\widehat U)$[10]。若要为一段具体字符串指定最短程序，还需选定通用描述机[11]。天文学家的底片交给这些读者的是同一幅图样。读者可以测定这种图样出现的频率，也可以追问用它作预报有多少收益，或描述这幅具体图样需要多长的程序。

## 一比特里保留了哪种证据

写入者看到两个独立公平位 $U=(U_1,U_2)$，封存一个经典比特 $M$ 后断开源。裁判随后公平抽取查询 $J$，与制备及写入所用的一切随机性独立。也可以固定查询，在同一公平制备系综上逐题检验。写入者与读者共享公开种子 $R$，它与 $U$、$J$ 独立。在查询 $J=j$ 上，裁判的装置产生二元事件 $B$，取一的概率为 $q_j(u)=[1+v_j(2u_j-1)]/2$，其中 $0\le v_j\le1$ 为可见度。给定 $(u,j)$，该事件的噪声重新抽取，与编解码独立，装置也不接收反馈。采样者凭记录和自己的随机性生成 $Y$。预报者须在本轮实际事件 $B$ 发生前锁定概率 $D$。每轮择一用途。

采样要逐个制备与查询组合检验。记 $P_Y^{u,j}$ 和 $P_B^{u,j}$ 为在每格内对公开种子及其他允许的随机性平均后的两个条件律。最坏格决定采样保真度

$$
F=1-\max_{u,j}\operatorname{TV}(P_Y^{u,j},P_B^{u,j}).
$$

预报者按单个事件承受 Brier 损失 $(B-D)^2$。每道题的平均损失减去全输入 Bayes 风险 $\mathbb E[q_j(1-q_j)\mid J=j]$，所得的单题超额记作 $L_j$。由事件噪声的条件独立性，有

$$
L_j=\mathbb E[(D-q_j(U))^2\mid J=j],\qquad \rho=\max_j L_j.
$$

以可读记录给出的后验均值作报告时，这个超额最小，等于记录尚未解释的事件概率方差[12]。随机访问码在查询揭晓后检验读者能否取回输入位[13]。信道合成考察给定通信和随机性预算时，能否生成规定的分布[14]。已有量化器让同一编码服务于重构与预报[15]，也有固定编码器供不同读头权衡失真与感知质量[16]。Banerjee 与 Montúfar 将逼近信道的能力联系到决策风险差[17]。这里逐种制备检验生成律，并以同轮独立产生的外部事件给预报计分。

在 $v_1=v_2=1/2$ 时，用一枚公开的公平币抽选要存的坐标。问中就输出存下的位，问错就抛一枚新的公平币，全部八格的目标律都精确。预报者问中时报 $1/4$ 或 $3/4$，问错时报 $1/2$。无记录时绝对 Brier 风险为 $8/32$，最优一比特记录降至 $7/32$，全输入再降至 $6/32$。无论是否同时要求精确采样，最小超额都是 $1/32$。改用对数损失，最优超额为每次预报 $[1-h_2(3/4)]/2=0.09436094\ldots$ 比特，其中 $h_2$ 是以比特计的二元熵。**读者可以给样本补上缺少的随机性。它对裁判本轮事件的概率知道多少，取决于写入者留下了什么。**

一份写入要兼顾两种用途，究竟要保留什么？对 $n$ 个独立公平位和最多 $m$ 种消息，写入分割 $f$ 对所问坐标给出后验偏向 $T_j=\mathbb E[2U_j-1\mid f(U)]$。写入器需要兼顾两个后验矩

$$
C_j=\mathbb E\lvert T_j\rvert,\qquad A_j=\mathbb E[T_j^2].
$$

前者决定采样可得的符号相关，后者给出所问输入符号的方差中可由记录解释的份额。两个量必须来自同一组写入规则及其混合权重。检验采样时，固定一次制备，对它可能留下的各种消息求平均。作预报时，固定已经读到的消息和公开种子，对仍与它们相容的各种制备求平均。记选择分割 $f$ 的概率为 $\lambda_f$，各权重非负且和为一。最坏格采样容差 $\eta=1-F$ 与最坏题预报超额上限 $\rho$ 可以同时达到，当且仅当同一组权重对每个查询 $j$ 满足

$$
\sum_f\lambda_f C_j(f)\ge (v_j-2\eta)_+,\qquad \frac{v_j^2}{4}\left(1-\sum_f\lambda_f A_j(f)\right)\le\rho.
$$

其中 $(z)_+=\max(z,0)$。两端可读的随机符号翻转把平均采样相关分摊到每一制备格（图 1，补充 S1–S2）。最优预报对所有问题都达到全输入精度，当且仅当记录几乎处处决定概率向量 $Q(U)=(q_j(U))_j$（S1）。若要保住一切后续决策的风险，则须满足统计充分性[18,19]。

两台裁判可以接收同一制备和查询，用各自独立的噪声产生同概率的两个事件。把评分所用事件换成另一个，已提交预报与被评分事件的联合律依然相同。**预报得分检验记录对事件概率的证据。要指出这个数据来自哪台裁判，还须找到能对应本轮的采集记录。**

![经典与量子记录的采样和预报前沿](figures/frontier.png)

**图 1　给定采样保真度时的预报精度。** 同一写入器配分用途读头，曲线给出所需最低保真度 $F$ 下的最小最坏查询 Brier 超额 $\rho$。**a**，两位输入。可见度 $(4/5,1/5)$ 下，经典曲线从 $4/425$ 升至 $4/125$，量子比特保持 $4/425$。虚线表示可见度 $(1/2,1/2)$ 下两类载体的共同结果。**b**，一个经典比特保存 $n=3,4,5$ 个输入位，可见度为 $1/2$。**c**，三个可见度均为 $0.7$ 的输入位，允许 $m=2,3,4$ 种经典消息。右端点标记最大可达保真度，图中展示高保真度区间。

共用同一概率刻度还会增加一项约束。仪表只显示一个数 $D\in[0,1]$，采样时以它为币的偏置，预报时将它原样交给裁判。表 1 各列分别优化写入器，给出 $\rho$ 的最小值。在任一双用途列内，两名读者都须使用同一个写入器。量子方案只传一个量子比特，不预共享纠缠。S5 对任意量子比特编码与允许的测量给出可恢复方差份额之和的上界。表中两位与三位的量子结果均有正交 Pauli 轴测量达到该界。

**表 1　按最坏查询计，相对全输入预报的最小 Brier 超额。**

| 制备与载体 | 只做预报 | 各选读头，$F=1$ | 共用刻度，$F=1$ |
|---|---:|---:|---:|
| 两位，$v=(4/5,1/5)$，一个经典比特 | $4/425$ | $4/125$ | $1/25$ |
| 同样的输入，一个量子比特 | $4/425$ | $4/425$ | $1/25$ |
| 两位半可见度，两种载体均可 | $1/32$ | $1/32$ | $1/16$ |
| 三位半可见度，一个经典比特 | $1/24$ | $3/64$ | $3/16$ |
| 三位半可见度，一个量子比特 | $1/24$ | $1/24$ | $1/8$ |

取 $v=(4/5,1/5)$。在最优经典坐标彩票中，只做预报时第一位占 $16/17$ 的试次，要求同一写入还可精确采样时占 $4/5$。精确采样时的最优**超额**风险是纯预报的 **3.4 倍**。比值 $(4/125)/(4/425)$ 的分子和分母都以全输入的风险为基准。这两套彩票的最坏绝对风险依次为 0.249412 和 0.248000。两道查询的固有事件噪声不同，换成绝对风险，两套装置的次序就会反过来。其他分割也可精确采样，但可能损失更多预报精度。三道查询都取半可见度时，达到采样极限的一比特经典写入须用带符号的多数分割。一个量子比特可以沿正交 Pauli 轴编码至多三个所问符号，把选轴留给读者。即使只有一道题，三种要求也能产生不同代价。若三个等概率制备取 $q\in\{0,1/4,1\}$，三列经典超额依次为 $1/96$、$1/32$ 和 $1/16$。

三道半可见度查询达到经典采样端点时，共用刻度只能报零或一。把 $3/16$ 的超额加上全输入时的事件噪声，其绝对风险为 $3/8$，高于恒报 $1/2$ 的 $1/4$。恒报能改善这项得分，却无法通过逐制备采样检验。

对两个半可见度输入，方形量子比特码在两条查询轴上的 Bloch 分量绝对值均为 $1/\sqrt2$。把锐测结果直接当作样本，得到 $F_{\mathrm{raw}}=(5-\sqrt2)/4\simeq0.896447$。以独立概率 $(1-1/\sqrt2)/2$ 翻转这个符号，采样幅度才降至 $1/2$，达到 $F=1$。预报使用保留下来的原始锐测结果，超额为 $1/32$。表 1 的共用刻度让同一个数承担两种用途，其代价随容许的采样误差而变（图 2 及补充资料 S3–S6 节）。

![两种用途共用一个显示概率的代价](figures/common_dial_cn.png)

**图 2　采样与预报共用一个显示概率的代价。** **a**，可见度 $(4/5,1/5)$ 下一个经典比特和一个量子比特的最小最坏查询 Brier 超额，每种协议分别优化写入器。**b**，两位半可见度输入、一个经典比特。最坏格容差达到 $\eta=1/8$ 时，共用刻度达到分读头最优值。六个空心圆是在允许 17 档报数时求得的线性规划解。**c**，对 $n=3,5,7,9$ 个公平输入位，各点取该维数所允许的最大逐格精确采样共同可见度。点线表示奇数维数 $n$ 增加时共用刻度超额的极限 $1/4$。各值均为模型预言。

**框 1　同一个概率的两种检验**

> 固定 $J=j$，记 $q=q_j(U)$，以下期望均在该题上计算。逐格精确采样要求 $\mathbb E[D\mid U]=q$。对实际外部事件可靠，要求 $\mathbb E[B\mid D]=D$，由新鲜事件噪声得 $\mathbb E[q\mid D]=D$。前一恒等式给 $\mathbb E[qD]=\mathbb E[q^2]$，后一恒等式给 $\mathbb E[qD]=\mathbb E[D^2]$，故 $D=q$ 几乎必然成立。这是无偏 Bayes 估计结果在有界概率变量上的应用[20,21]。
>
> 允许仪表在单位区间内取任意实数，包括有正概率的刻度。用实际报数分布下的 $\delta_j=\operatorname*{ess\,sup}_{D\mid J=j}|\mathbb E[B\mid D,J=j]-D|$ 度量可靠性。两个半可见度查询只用一个经典比特时，若采样误差至多为 $\eta=1-F$，最小的最坏查询校准容差为 $(1/4-2\eta)_+$。用试次编号连接两项检验。按制备分组检查采样，按实际报数分组，用同轮外部事件检查可靠性。有限刻度可以逐一检查每个有正概率的报数。连续显示分箱后测到的是各箱的平均残差，它可以掩盖箱内不同报数的偏差。

## 薛定谔的猫与开箱前的指针记录

在薛定谔的思想实验中，猫的生死与一个微观事件相连[22]。这里给箱内的指针接上十个寄存器，在人开箱以前，它们已经可以抄下同一个读数。从已校准的寄存器可以读出分支指示。要检验指针是否与猫一致，须在同一校准试次中配对读取二者。两台仪器都可有一半读数指左，它们与猫的关联却可以恰好相反。还有第三个问题，产生这些读数的制备是否保留了相对相位？

把猫与触发器作为一个系统。用 $|A\rangle,|D\rangle$ 表示它的两条正交分支，$|m_A\rangle,|m_D\rangle$ 表示正交仪表态，$|e_A\rangle,|e_D\rangle$ 表示归一化的环境标记。记 $|a\rangle=|A,m_A,e_A\rangle$ 和 $|d\rangle=|D,m_D,e_D\rangle$。比较等先验的两种制备。一种具有已校准的相位 $\phi$。另一种将相位随机化，在两条分支张成的逻辑子空间内得到等权非相干混合态。两种态分别为

$$
|\Psi_\phi\rangle=(|a\rangle+e^{i\phi}|d\rangle)/\sqrt2,\qquad
\omega_{\mathrm{mix}}=(|a\rangle\langle a|+|d\rangle\langle d|)/2.
$$

两种制备都给出相同的公平指针读数，十份忠实副本也总是一致。另用两种等概率的分支制备作校准，一个指针就携带关于已知分支标签的**一比特**信息。在相干与混合的制备系综中，同一指针关于裁判程序标签的互信息为**零比特**。分支标签属于校准系综。若要断定整个猫箱只实现了一条分支，还需给出额外动力学或诠释前提。按指针读数写条件态时，该读数已经是条件[23,24]。

检验相位，读者须把手伸到多远？令 $g=|\langle e_A|e_D\rangle|$，迹距离取 $D_{\mathrm{tr}}(\rho,\sigma)=\|\rho-\sigma\|_1/2$。只读仪表时它为零。对环境取偏迹，猫与仪表的交叉项 $|A,m_A\rangle\langle D,m_D|$ 的系数为 $e^{-i\phi}\langle e_D|e_A\rangle/2$。相干态减混合态的本征值为 $\pm g/2$，故距离为 $g/2$。相干控制所指定的完整态给出距离 $1/2$。在全箱端口，读者拥有已校准的相位参考，可以在不可逆读出前相干控制猫、仪表和全部环境标记，包括任何指针副本。裁判的制备标签、相位随机化密钥和任何净化参考体都留在接口之外。等先验下，只读仪表的单轮最优正确率为 $1/2$，加上猫为 $1/2+g/4$，掌握完整态为 $3/4$（图 3a）。全局观测量 $e^{-i\phi}|a\rangle\langle d|+e^{i\phi}|d\rangle\langle a|$ 在相干态和混合态上的期望分别为一和零，可以用重复制备区分这两个期望。若另行比较已知相位分别为 $\phi$ 和 $\phi+\pi$ 的两个等幅纯态，这两个态正交，在完整相干控制下可以无误判别。 若一份能完全区分指针的副本始终不受控制，它也属于取偏迹时的环境，使有效重叠归零。

单独截获一片环境，读者能知道什么？对两个等概率纯标记，若重叠为 $g_i$，Helstrom 判别界给出只读该片段的最优分支判别率 $(1+\sqrt{1-g_i^2})/2$[25]。正交标记可无误识别分支。在等幅相干制备中，若其余全部标记均可相干控制，重叠满足 $0<g_i<1$ 的标记给出部分分支证据，互补系统仍可检出相位对比。相同标记不携带分支证据。在无破坏乘积监测模型中，客观记录的理论将片段访问与指针的可辨性及剩余相干性联系起来[26]。正交的指针态可以复制。一族态能经同一信道精确广播，当且仅当它们两两对易[27]。即使只测一个量子比特，也要知道读者手中还保留哪些系统。没有量子侧信息时，正交 Pauli 轴的测量熵满足 $H(X)+H(Z)\ge1$ 比特；若保留量子记忆 $Q$，则有 $H(X\mid Q)+H(Z\mid Q)\ge1+S(L\mid Q)$，其中 $L$ 是所测比特，$S$ 是条件冯诺依曼熵。Bell 对使右端降为零[28]。

设两分支权重为 $p,1-p$，各分支的条件标记为纯乘积态，逐个重叠为 $g_i$，另有因子 $|\kappa|\le1$ 衰减相干性。若掌握猫、仪表及标记子集 $K$，相对于去相干对照的距离为 $D_K=|\kappa|\sqrt{p(1-p)}\prod_{i\notin K}g_i$。理想相干逆写入后作等权干涉，条纹可见度为 $2D_K$。对等幅纯制备，若三个重叠均为 $0.7$，找回零至三个标记得到的对比度依次为 $0.343,0.49,0.7,1$。回收成本相等时，先取回重叠最小的标记能让可见度最大。留下一份不可访问的正交副本，局部条纹就完全消失。**观察者写入一个独立标记，既能让别处的读者取得分支证据，也会改变后来者要做干涉时必须掌握多大一部分猫箱。** 机械振子猫态[29]和纳米颗粒的物质波干涉[30]给出了两种检测相干性的实验实例。

标记间若有关联，足以恢复相干性的控制范围也会改变。对一般的环境分支纯态，$D_K$ 中的乘积要换成 $\operatorname{Tr}_{\bar K}|e_A\rangle\langle e_D|$ 的迹范数，$\bar K$ 是未取回的标记。令两个标记寄存器的条件态为 Bell 态 $|\Phi^\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2$。任一寄存器在两分支的边缘态都是 $I/2$，两个整体标记却正交。两份都取不到时，干涉消失。连同猫和仪表取回**一份**标记，交叉算符就是 $Z/2$，其中 $Z$ 作用于取回的那份标记，迹范数为一。联合相干控制这三个系统，已经可以恢复等幅纯态的完整判别距离 $1/2$。补充资料 S8 节给出了通式。同一片段能指认哪条分支、能帮助找回多少相干性，这两问检验它的不同性质。环境辅助的相干恢复与交叉算符迹范数之间的联系见文献[31]。跨时刻冗余记录还涉及历史的一致性[32]。

## 猫箱里留给下一位观察者的两个问题

用一个编码量子比特，就能把选择问题的机会交给读者。令 $|0_L\rangle,|1_L\rangle$ 表示可访问的猫与仪表两条分支，$Z_L$ 为分支轴，$X_L$ 为校准相位轴。裁判公平抽取一项任务，再公平抽取该任务内的一个标签。分支题的两种制备是 $|0_L\rangle$ 和 $|1_L\rangle$。历史题用 $(I+sgX_L)/2$ 和 $I/2$，标签由实际使用的制备程序给出。两项任务都配独立公平的标志 $s=\pm1$。它设置相干制备的符号，对分支制备没有影响。裁判等早读记录锁定后才揭晓任务与标志。对标志平均，两项任务的边缘态同为 $I/2$，所有试次都计分。若直到解码仍不揭晓标志，历史题两种标签的平均态就完全相同。

早读者作一次固定测量，只保留长度不限的完整经典记录，随后交出量子比特。没有其他携带输入信息的通道。晚读者保留量子比特，等揭晓后再按题测 $Z_L$ 或 $sX_L$。记硬判决的猜测偏差为 $b=2P_{\mathrm{guess}}-1$。若 $g>0$，两道题的早读偏差满足

$$
b_Z^2+(2b_H/g)^2\le1.
$$

这条椭圆界适用于任意早测，包括公开抽选仪器和连续读出的测量（S9）。倾斜测量 $\cos\theta\,Z_L+\sin\theta\,X_L$ 的角度 $\theta$ 从零变到 $\pi/2$ 时，恰好描出上边界圆弧。晚读者在揭晓后再选轴，可以达到 $(1,g/2)$。在 $g=0$ 时，两个程序标签给出相同的态。路径–相位互补及熵不确定性刻画了相关的物理约束[33,34]。这里关心的是，任务揭晓时，已经锁定的读数还允许读者作出怎样的判决[35]。

取 $g=1/2$，两题等权。在所有早测方案中，平均正确率最高为 $1/2+\sqrt{1+g^2/4}/4\simeq0.757694$。晚选读出达到 $3/4+g/8=0.8125$。历史题上，$sX_L$ 的两种结果给出相干制备的后验概率 $3/5$ 和 $1/3$。相对于公平先验，期望 Brier 损失减少 $1/60$，对数损失减少 $0.048795$ 比特。这里计算的是相对于先验的增益，表 1 计算的是相对于全输入的超额。

要求报告概率，读者可能会选择另一台仪器。Brier 增益是相对盲报、按均方误差计算的损失降幅。对每道题，用增益除以只做该题时的最优增益。早测的两项归一化增益相加至多为一（图 3b）。在分支轴与相位轴之间公开抽签，并保留轴号与读数，可以达到整条边界。对不相容观测量的联合近似也会在参数估计中产生精度权衡[36]。在这里，读者要判断的是裁判标签。取 $g=1$，固定测 $45^\circ$ 倾斜轴的仪器在两道题上都比等权抽轴猜得准。二者的分支 Brier 增益同为 $1/8$。对制备程序报概率时，倾斜测量的增益为 $1/28$，抽轴为 $1/24$。为两台仪器分别重复制备，在各自的试次上用裁判标签同时给判决和概率打分，便可检验预言的差值 $1/168$（补充 S9）。

能否把读头的选择留到以后，还取决于载体能保存多久。存储噪声给出另一项检验。独立校准 $g>0$，只让晚读量子记忆发生均匀退极化，Bloch 向量乘上 $0\le\gamma\le1$。晚读的两项猜测偏差变为 $(\gamma,\gamma g/2)$，在 $\gamma>1/\sqrt2$ 时越过早测圆弧。若要超过早测的最优**平均**正确率，则须 $\gamma>\sqrt{1+g^2/4}/(1+g/2)$，在 $g=1/2$ 时约为 $0.82462$。两个门槛之间，分题的偏差可以显示晚选的收益，而平均分会漏掉它。若事先选定加权分数 $b_Z+2b_H/g$，早测上界为 $\sqrt2$，晚读值为 $2\gamma$，同样能检出较低的门槛。对两题给出同时置信区间，并传递重叠校准的不确定性，便可检验这个预言。

读者也能对写入通路本身作干预。甲装置在初始空白的标记 $R_\phi$ 上施加已校准的受控实旋转，乙装置在初始空白的 $E_\phi$ 上施加同一旋转。只读主系统，两者实现相同的退相干信道。取标记重叠 $g=1/2$，让等幅输入采用相反的相位符号。先直接读取作参照，再用两组试次分别逆转 $R_\phi$ 和 $E_\phi$ 写入。甲组的三个对比度为 $(0.50,1,0.25)$，乙组给出 $(0.50,0.25,1)$（图 3c）。接错的逆门增加一份标记，使 $g$ 再乘一次 $g$。若甲装置占试次的份额为 $\lambda$，读出操作的分配独立于写入通路，两种逆门对比度之差为 $(2\lambda-1)(1-g^2)$。在线路等先验时，逆转 $R_\phi$ 写入，仅测量并锁定主系统逻辑 $X_L$ 的读数，两份标记都不可读取。之后才揭晓独立公平的输入相位符号。凭这份记录作最优线路判别，单轮正确率为 $11/16$。揭晓前单看已锁定的读数，两种线路都只给公平币。若能将量子比特和两份标记相干保存至相位揭晓，面对的则是重叠为 $(1+g^2)/2=5/8$ 的两个纯线路态，正确率可达 $(1+\sqrt{1-(5/8)^2})/2\simeq0.890312$。这两种读出同时改变了测量时刻和可访问的标记。相干控制可以揭示信道实现方式的差别[37]。**在这个例子里，观察者选择一次逆写入，让究竟是哪台器件写过标记变成可检验的问题。**

![猫箱中分支、制备程序与写入通路的信息](figures/cat_information_zh.png)

**图 3　猫箱里保留了哪些可区分的差异？** **a**，比较相干制备与等权非相干混合。环境标记重叠为 $g$ 时，只读仪表、联读猫与仪表、相干操控全箱的迹距离依次为 $0$、$g/2$、$1/2$。**b**，取 $g=1/2$，分支轴与制备程序轴分别以该项评分的对应单任务最优值归一化。圆弧是早读猜测偏差的边界（阴影），虚线是早读 Brier 增益的边界，空心菱形给出两种评分下的晚选点。**c**，在同一重叠下，依次直接读出、逆转 R、逆转 E，只读取主系统的相位对比，两份标记均不可读取。同类符号左右错开以便辨认。各面板均为模型预言。

### 第二位观察者能复核哪份记录？

把同一指针的忠实副本交给两名读者。用 Timpson 的区分说，两份副本是同一信息类型的两个物理实例[38]。要解释眼前这两份为何恰好一致，须追溯各自的写入通路。在关系量子力学中，相互作用所确立的量值相对于参与其中的系统而成立[39]。分支与仪表的配对检验进一步问，第三个系统何时能取得关于这一关系的记录。量子达尔文主义给出了扩大可读范围的一种机制。不同读者截取环境的不同片段，均能读到同一项指针区别[40,41]。即使没有人掌握相位检验所需的标记，他们也可以就指针达成一致。

现在让一位读者有机会在读数前逆转一次写入。Wheeler 的参与性观点把注意力引向仪器的选择，问具体哪套仪器才使某个问题可以回答[42]。在这里，逆门改变了读者能从过去的耦合中取得的证据。量子贝叶斯主义（QBism）把行动者的行动和预期置于量子概率赋值的中心。历史题的两个后验说明，得到两种相位读数后，读者对实际制备程序会有怎样不同的预期[43]。按本文所提的物理理解，仪表可以在任何人给出这些概率之前就已写下记录。多一份副本能让另一名读者知道第一只指针指向哪里。再作一次独立采集，则有机会发现全部副本共同继承的误写。下一位观察者能够做哪一项操作，决定了一致性能够支持哪一种判断。

## 热探针读到了什么

热探针给写入操作一个能量尺度。将等概率源自旋 $s=\pm1$ 钳住，使探针 $x=\pm1$ 在温度 $T$ 的热浴中达到平衡。记耦合能量为 $J_{\mathrm{c}}$，则 $H_s(x)=-J_{\mathrm{c}}sx$，$\beta=1/(k_{\mathrm{B}}T)$，由此得 $P(x\mid s)=e^{\beta J_{\mathrm{c}}sx}/[2\cosh(\beta J_{\mathrm{c}})]$。读到 $x$ 后，源取正自旋的自然对数后验赔率为 $2\beta J_{\mathrm{c}}x$，两者的相关为 $v=\tanh(\beta J_{\mathrm{c}})$。在 $\beta J_{\mathrm{c}}=(\ln3)/2$ 时，探针实现半可见度信道。它与源的互信息为 $1-h_2((1+v)/2)$ 比特，在这里约为 $0.18872$ 比特。坐标彩票有一半试次错过所问的位，恰好损失其中一半信息。对正则分布中的微观态有 $-\ln\pi_i=\beta E_i+\ln Z_{\mathrm{th}}$，$Z_{\mathrm{th}}$ 是配分函数。能量给出赔率。若两只自旋都自由且没有外场，交换它们，平衡联合律仍相同。**钳住一端、冻结另一端，再使它们分离，才给相关赋予了写入方向，也给读者留下了关于一次具体接触的记录**[44]。计算达到平衡所需的时间，还须指定动力学，例如自旋翻转过程[45]。

考虑把存有裁判本轮实际事件 $B$ 的经典寄存器复位。令 $Z=(M,R,J)$ 为可访问的侧信息。事件寄存器的逻辑状态简并。两套协议都把哈密顿量恢复到初值，初末端点各逻辑扇区自由能相等，且与其他寄存器无耦合。热浴初始平衡并独立于寄存器。控制器可以读取并保留经典侧信息，据此选择相应的等温准静态协议。在可逆极限，平均输入功的下确界为 $k_{\mathrm{B}}T\ln2\,H(B\mid Z)$，熵以比特计（补充资料 S10 节）。若再把 $U$ 交给控制器，下确界就降低 $k_{\mathrm{B}}T\ln2\,I(B;U\mid Z)$。这是将以比特计的最优对数预报超额换算为功。半可见度彩票给出的功差为 $0.065406\,k_{\mathrm{B}}T$。读者另行生成的替代样本 $Y$ 可以复现每一个事件条件律，给定 $Z$ 后 $Y$ 却与 $U$ 独立。若复位这个样本，多掌握 $U$ 所能额外节省的功为零。即使频率相同，究竟写入了哪只寄存器仍有热学后果[46,47,48,49,50]。

现在固定控制器可用的侧信息 $Z$，改换待复位的位。逐格精确采样给出 $H(B\mid U,J)=H(Y\mid U,J)$。外部事件由 $U,J$ 与新噪声产生，替代样本则由读者手里的 $Z$ 和新随机数产生。链式法则给出

$$
H(B\mid Z)-H(Y\mid Z)=I(B;U\mid Z)+I(Y;Z\mid U,J).
$$

在公平坐标彩票中，等式左边的两项条件熵依次为 $0.90563906$ 和 $0.50000000$ 比特。差额中，$0.09436094$ 比特是记录之外仍可从源取得的真实事件信息。另有 $0.31127812$ 比特是给定制备和查询后，记录对生成样本仍提供的信息。在同样的可逆控制条件下，复位真实事件比复位替代样本平均多需 $0.40563906\,k_{\mathrm B}T\ln2$ 的功。读者参与了生成样本，即使给定源，知道选中了哪个坐标也有助于预测这个样本。局部控制下可利用的相关，同样会改变功的收支[51]。

核算整机循环，还需计入准备热浴和探针的功，以及接通和撤去耦合、恢复控制器所做的功。取外界对器件做功为正的 $W_{\mathrm{in}}$，器件吸热为正的 $Q_{\mathrm{in}}$，热力学第一定律即 $\Delta E=W_{\mathrm{in}}+Q_{\mathrm{in}}$。与读端隔离的驱动可以改变功而保持探针响应律相同。须直接测驱动功，或同时测热流并结算内能变化。闭合循环上 $\Delta E=0$，于是 $W_{\mathrm{in}}=-Q_{\mathrm{in}}$。

单分子荧光实验已经测量了腺苷酸激酶的构象动力学[52]。状态预测信息瓶颈依据选定的未来状态学习轨迹的压缩表征[53]。这里可另作一项试验，先封存早期光子记录，再揭晓时间窗，用同一条留出轨迹中的实际荧光事件给预报打分。随机重排构象帧可以保留系综分布，却会打破时间配对[54]。要将某次得分对应到某个分子，试次编号和采集时间必须能追溯到这个分子的原始记录。

信息的物理本质是什么？我们的出发点是，一个系统可以将另一个系统中的差异记录下来。实际曝光赋予底片以具体来历。猫箱里的指针把分支指示留给另一位读者。在新的一次制备中，回收环境标记还可能使相位重新可测。现在设想一张底片提示某颗恒星昨夜变亮了。如果恰好在星像位置有一道划痕，忠实副本也会把它保存下来。**曝光日志可以查实底片记录的是哪一夜。另一台仪器在同一夜独立采集的星光，则可以检验变亮的究竟是不是那颗恒星。**

## 版本与制稿说明

早先发布于 alphaXiv 的文章提出了这一记录观点及两位输入的例子[55]。本版给出同一写入器的联合边界、共用刻度的代价以及指定读出端口的猫箱检验。各图展示理论预言或按所述模型计算的结果。

## 作者贡献与 AI 使用说明

Chuanyang Liu 提出了论文的核心思路与思想、关键洞见和关键公式，构思了主要实验设计及其思路，并确定了论文框架。GPT-6.2 Astra 完成了全文写作、具体计算、文字润色、稿件排版和引文的最终核对。

## 参考文献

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
