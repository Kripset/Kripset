# The problem and the thesis

A unit sits at a stable equilibrium. Something alters it once, and it
settles somewhere else. The unit can be a person whose regulation a
disease changes, a structure whose stiffness damage lowers, or any
engineered or biological system linearised near equilibrium. I observe
the altered unit and want the state it would occupy now without the
alteration. I call that state the *reference* and write it $m_0$. It was
never observed after the alteration, and often not before either.

This paper is the domain-free half of a split. It contains no physiology
and no simulation of a disease. Its subject is the identification
question itself: what the altered system tells about $m_0$, what it does
not, and what kind of further information closes the gap. The companion
paper applies the results to the recovery of human baselines.

#### The central thesis.

Stated informally, the thesis is this. *The altered equilibrium carries
essentially no information about the reference. Every successful
recovery breaks this gauge with information from outside the altered
state. I sort that information by its source: the unit’s own behaviour
after the alteration (Route 1), other units (Route 2), and records and
preserved laws of the unit (Route 3). The sorting is a convention made
precise in Remark <a href="#rem:partition" data-reference-type="ref"
data-reference="rem:partition">42</a>, not a theorem. For each route
there is an exact condition under which the reference is identified, an
exact description of what is left when the condition fails, and a
precision bound fixed by one geometric quantity: the part of the
reference’s loading that the nuisance directions cannot imitate. The
routes are not rivals: one pooled information matrix decides when routes
that fail alone succeed together, and routes that succeed alone can be
checked against one another.*
Theorem <a href="#thm:central" data-reference-type="ref"
data-reference="thm:central">41</a> states the thesis formally and
assembles the proofs.

#### What is borrowed and what is added.

Most tools here are standard, and I name them where they are used.
Identifying the parameters of a linear dynamical system from what is
observed is the subject of structural identifiability (Bellman and
Åström, 1970; Walter and Pronzato, 1997; Raue et al., 2009), and the
identified set is the object of partial identification (Manski, 2003;
Tamer, 2010). The local criterion is Rothenberg’s (1971), extended to a
function of the parameters. The precision statements are Cramér-Rao and
Frisch-Waugh-Lovell algebra, the singular case is Stoica and Marzetta
(2001), the constrained bound is Gorman and Hero (1990) and Stoica and
Ng (1998), and the prior-assisted bound is the van Trees inequality (Van
Trees, 1968; Gill and Levit, 1995). The norm-bounded reference set is
the backward-error set of Rigal and Gaches (1967) and Oettli and Prager
(1964), studied as a robust or set-membership problem by Schweppe
(1968), Milanese and Vicino (1991), El Ghaoui and Lebret (1997) and
Calafiore and El Ghaoui (2004). Superadditivity of pooled information is
concavity of the Schur complement (Ando, 1979; Zhang, 2005); the
agreement statistic is Cochran’s (1954) $Q$, Hausman’s (1978) test for
two routes and Hansen’s (1982) test in general; shrinkage toward a
cohort is empirical Bayes (Robbins, 1956; Efron and Morris, 1973); and
the shared-gain construction is the internal standard and standard
addition of analytical chemistry (Harris, 2015). What I add is the
problem these tools are pointed at and the application of them to it:
the sharp form of the gauge
(Theorem <a href="#thm:gauge" data-reference-type="ref"
data-reference="thm:gauge">3</a>(b)); the reduction of every route to
one criterion (Section <a href="#sec:engine" data-reference-type="ref"
data-reference="sec:engine">4</a>); the drift results and their
dependence on what is known about the growth law
(Theorem <a href="#thm:drift" data-reference-type="ref"
data-reference="thm:drift">8</a>); the memory results, namely the angle
law as a recovery condition, the kernel horizon and the flat-path
impossibility (Theorems <a href="#thm:angle" data-reference-type="ref"
data-reference="thm:angle">9</a>
and <a href="#thm:kernel" data-reference-type="ref"
data-reference="thm:kernel">11</a>); the invariant mechanism inside
Route 1 (Section <a href="#sec:invariants" data-reference-type="ref"
data-reference="sec:invariants">5.3</a>); the cohort identity of Route 2
(Theorem <a href="#thm:centred" data-reference-type="ref"
data-reference="thm:centred">28</a>); and the assembly of the routes in
Section <a href="#sec:together" data-reference-type="ref"
data-reference="sec:together">8</a>, whose individual steps are
standard.

# Setting

<div id="as:ref" class="assumption">

**Assumption 1** (Reference). Before the alteration the unit obeys
$\dot m = Am + g$ on $\mathbb{R}^p$, with $A$ Hurwitz and $g\neq 0$. Its
reference is $m_0 = -A^{-1}g$.

</div>

<div id="as:alt" class="assumption">

**Assumption 2** (Alteration). After the alteration it obeys
$\dot m = A'm+\tilde g$ with $A' = A+\Delta$ Hurwitz and
$\tilde g= g + b$. Its adapted state is
$m_{\mathrm a}= -A'^{-1}\tilde g$.

</div>

<div id="as:obs" class="assumption">

**Assumption 3** (Observation). The data identify $A'$ and $\tilde g$.
They do not identify $A$, $g$, $\Delta$ or $b$ separately.

</div>

Write $\theta = (A,g)$ for the pre-alteration system,
$\theta'=(A',\tilde g)$ for the observed one and $M(\theta) = -A^{-1}g$
for the reference map. Norms are Euclidean on vectors and spectral on
matrices, after each coordinate has been scaled to a stated reference
unit, since every width below depends on that scaling.

The linear form is the first-order description of any smooth stable
system near equilibrium. The forcing offset $b$ is kept general on
purpose. Assuming $b=0$ means the alteration changes only rates and
couplings, which is false whenever the alteration moves a set point
(near a set point $x^*$ the linear forcing is $-J(x^*)x^*$, so moving
$x^*$ moves the forcing). The special case has its own label, and I
never assume it unless I say so.

<div class="assumptionzero">

**Assumption A0 (rates only) 1**. The alteration leaves the forcing
unchanged: $b=0$, so $\tilde g=g$.

</div>

A3 always means Observation. Every result below says whether it needs
A0.

<div id="def:fibre" class="definition">

**Definition 1** (Classes, fibres and identified sets). An *alteration
class* $\Gamma\subseteq\mathbb{R}^{p\times p}\times\mathbb{R}^p$ is a
set of pairs $(\Delta,b)$ the modeller asserts contains the true one.
The *fibre* of $\theta'$ is
$$F_\Gamma(\theta') = \{\theta=(A,g):\ A \text{ Hurwitz},\ g\neq 0,\ (A'-A,\ \tilde g-g)\in\Gamma\},$$
the set of pre-alteration systems the observation cannot tell apart. The
*identified set* is $I_\Gamma(\theta') = M(F_\Gamma(\theta'))$. The
reference is *identified* when $I_\Gamma$ is a single point.

</div>

The identified set is the object of partial identification (Manski,
2003; Tamer, 2010); here it is computed for the reference map of a
linear system.

<div id="tab:notation">

| Symbol                                                               | Meaning                                                                                                  |
|:---------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------|
| $\theta=(A,g)$, $m_0$                                                | Pre-alteration system and its equilibrium, the reference (target)                                        |
| $\theta'=(A',\tilde g)$, $m_{\mathrm a}$                             | Observed altered system and its equilibrium, the adapted state                                           |
| $\Delta$, $b$                                                        | Alteration of the dynamics and offset of the forcing                                                     |
| $r(m)=A'm+\tilde g$                                                  | Residual field; $r(m_{\mathrm a})=0$, $r(m_0)=\Delta m_0+b$                                              |
| $\Gamma$, $F_\Gamma$, $I_\Gamma$                                     | Alteration class, fibre, identified set (Definition <a href="#def:fibre" data-reference-type="ref"       
                                                                        data-reference="def:fibre">1</a>)                                                                         |
| $\sigma=\sigma_{\min}(A')$, $\xi=\rho/\sigma$                        | Smallest singular value of $A'$; size ratio of the norm class                                            |
| $\mu$, $\bar M$, $\varphi$                                           | Noise-free data map, reference map written on all unknowns, all unknowns of a route                      |
| $I^{\mathrm{eff}}_\psi$                                              | Efficient information for a scalar $\psi$ (Theorem <a href="#thm:info" data-reference-type="ref"         
                                                                        data-reference="thm:info">6</a>)                                                                          |
| $a$, $a'$, $\vartheta$                                               | Pre- and post-alteration loadings of memory units, and the angle between them                            |
| $\bar K$, $P$                                                        | Pre-alteration share and post-alteration exposure of a kernel memory                                     |
| $\kappa$                                                             | An unknown gain                                                                                          |
| $\tau$                                                               | Prior standard deviation of a scalar target (Proposition <a href="#thm:claimB" data-reference-type="ref" 
                                                                        data-reference="thm:claimB">31</a>)                                                                       |
| $c$, $q$, $k$, $\alpha$, $\beta$, $\lambda$, $\delta$, $K$, $L$, $r$ | Reused locally; each is defined where it is used and means nothing outside that result                   |

Notation.

</div>

The residual field $r(m)=A'm+\tilde g$ vanishes at $m_{\mathrm a}$. The
next identity is the whole of what the altered system says about the
reference.

<div id="prop:master" class="proposition">

**Proposition 2** (Master identity). *Under A1 and A2, (a)
$r(m_0) = \Delta m_0 + b$ and
$m_0 - m_{\mathrm a}= A'^{-1}(\Delta m_0 + b)$. (b) For any candidate
$(\hat A,\hat g)$ with $\hat A$ invertible and
$\hat m = -\hat A^{-1}\hat g$,
$\hat A(m_0-\hat m) = (\hat A - A)m_0 + (\hat g - g)$, so
$\|\hat m - m_0\|\le (\|\hat A - A\|\,\|m_0\| + \|\hat g - g\|)/\sigma_{\min}(\hat A)$.*

</div>

<div class="proof">

*Proof.* (a) $A'm_0+\tilde g= (A+\Delta)m_0 + g + b = \Delta m_0 + b$
because $Am_0+g=0$; subtract $A'm_{\mathrm a}+\tilde g=0$. (b)
$\hat A m_0 + \hat g = (\hat A - A)m_0 + (\hat g - g)$ and
$\hat A\hat m + \hat g = 0$; subtract and use
$\|\hat A x\|\ge\sigma_{\min}(\hat A)\|x\|$. ◻

</div>

Every estimator in this paper, whatever the route, produces a candidate
healthy system $(\hat A,\hat g)$ or a direct constraint on $m_0$, and
part (b) converts the error of the system into the error of the
reference.

# The gauge: what the altered system leaves open

<div id="thm:gauge" class="theorem">

**Theorem 3** (Gauge). *Let $\theta'=(A',\tilde g)$ satisfy A2 with
$\tilde g\neq 0$.*

1.  *If the class leaves the forcing offset free,
    $\Gamma\supseteq\{0\}\times\mathbb{R}^p$, then
    $I_\Gamma(\theta') = \mathbb{R}^p\setminus\{0\}$.*

2.  *Under A0 with the alteration of the dynamics unrestricted,
    $\Gamma = \mathbb{R}^{p\times p}\times\{0\}$, the identified set is
    $$I_\Gamma(\theta') = \mathbb{R}^p\setminus\{c\,\tilde g:\ c\le 0\}\quad (p\ge 2),\qquad I_\Gamma(\theta') = \{m:\ m\tilde g>0\}\quad (p=1).$$*

*So the altered system excludes only the origin when the forcing may
change, and one closed half-line through the origin under A0. No
estimator that uses only $\theta'$ has a bounded error over either
class.*

</div>

<div class="proof">

*Proof.* (a) For $m\neq 0$ take $A = A'$, which is Hurwitz, and
$g = -A'm\neq 0$. Then $M(A,g)=m$ and
$(A'-A,\tilde g-g) = (0,\tilde g+A'm)\in\Gamma$. The value $m=0$ would
need $g=0$, which A1 excludes.

\(b\) Here $g=\tilde g$ and $A$ ranges over Hurwitz matrices with
$Am=-\tilde g$. Suppose first $m=c\tilde g$. Then $c\neq 0$ because
$\tilde g\ne0$, and $A\tilde g= -\tilde g/c$, so $-1/c$ is an eigenvalue
of $A$. A Hurwitz $A$ needs $-1/c<0$, that is $c>0$. Conversely, for
$c>0$ the matrix $A=-(1/c)I$ is Hurwitz and maps $m$ to $-\tilde g$.
This settles $p=1$ and the ray for $p\ge 2$.

Now let $p\ge 2$ and $m$, $\tilde g$ be linearly independent. Complete
them to a basis $(m,\tilde g,w_3,\dots,w_p)$ of $\mathbb{R}^p$ and
define $A$ by $Am=-\tilde g$, $A\tilde g= \alpha m + \beta\tilde g$ and
$Aw_i = -w_i$, with $\alpha>0$ and $\beta<0$. In this basis $A$ is block
diagonal with blocks
$\left(\begin{smallmatrix}0&\alpha\\-1&\beta\end{smallmatrix}\right)$
and $-I_{p-2}$. The first block has trace $\beta<0$ and determinant
$\alpha>0$, so both its eigenvalues have negative real part, and $A$ is
Hurwitz with $M(A,\tilde g) = m$. The class allows $\Delta = A'-A$.
Unboundedness of every estimator’s worst-case error follows because the
identified set is unbounded. ◻

</div>

Theorem <a href="#thm:gauge" data-reference-type="ref"
data-reference="thm:gauge">3</a>(b) is sharper than the half-space
$\{m^\top\tilde g>0\}$ that a negative definite $A$ would give. For
$p\ge2$ even states on the far side of the origin are possible
references, because a Hurwitz matrix need not be negative definite. The
practical meaning is blunt. An altered equilibrium, however precisely
measured, carries no usable information about the reference until the
class is restricted or information is added. I call this the *gauge*: a
family of pre-alteration systems that produce the same observation and
disagree about $m_0$. The word is used in the same sense as the gauge
freedom of bundle adjustment in computer vision (Triggs et al., 2000),
an unobservable family of parameter values, not in the sense of physics.

#### Restricting the class: the norm-bounded set.

The first way out restricts the class by size. It is a restriction of
the class, not an item of information, so it belongs to no route. It is
not new.

<div id="prop:norm" class="proposition">

**Proposition 4** (Norm class; Rigal and Gaches, 1967). *Let
$\Gamma_\rho = \{(\Delta,b):\ \|\Delta\|\le\rho,\ \|b\|\le\beta\}$,
$\sigma = \sigma_{\min}(A')$, $\xi = \rho/\sigma$ and
$S=\{m:\ \|A'm+\tilde g\|\le\rho\|m\|+\beta\}$. (a) $m_0\in S$. (b) If
$\xi<1$, every $m\in S$ satisfies
$\|m-m_{\mathrm a}\|\le(\rho\|m_{\mathrm a}\|+\beta)/(\sigma-\rho)$. (c)
If $\beta=0$ and $\xi\ge1$, $S$ contains a half-line, so for $\beta=0$
the set is bounded if $\xi<1$ and unbounded if $\xi\ge1$. (d) Let
$r_{\mathbb C}(A')=\min_{\omega\in\mathbb{R}}\sigma_{\min}(A'-i\omega I)$
be the complex stability radius of $A'$, so
$r_{\mathbb C}(A')\le\sigma$. If $\rho<r_{\mathbb C}(A')$, then
$I_{\Gamma_\rho}(\theta')=S\setminus\{0\}$: every nonzero point of $S$
is the reference of an admissible system. For
$r_{\mathbb C}(A')\le\rho<\sigma$, $S\setminus\{0\}$ is an outer bound,
$I_{\Gamma_\rho}(\theta')\subseteq S\setminus\{0\}$.*

</div>

<div class="proof">

*Proof.* (a) is
Proposition <a href="#prop:master" data-reference-type="ref"
data-reference="prop:master">2</a>(a). (b) For $m\in S$,
$\sigma\|m-m_{\mathrm a}\|\le\|A'(m-m_{\mathrm a})\| = \|A'm+\tilde g\|\le\rho\|m\|+\beta\le\rho\|m_{\mathrm a}\|+\rho\|m-m_{\mathrm a}\|+\beta$;
rearrange. (c) Let $v$ be a unit right singular vector for $\sigma$,
signed so that $v^\top m_{\mathrm a}\ge0$, and $m_t = m_{\mathrm a}+tv$.
Then $\|A'm_t+\tilde g\| = t\sigma$ and $\|m_t\|\ge t$, so
$\|A'm_t+\tilde g\|\le\rho\|m_t\|$ for all $t\ge0$ once $\rho\ge\sigma$.
(d) The reference is nonzero because $g\ne0$, so
$I_{\Gamma_\rho}\subseteq S\setminus\{0\}$ by (a). Conversely let
$m\in S$, $m\ne0$, and $r=A'm+\tilde g$, so $\|r\|\le\rho\|m\|+\beta$.
Split $r=r_1+r_2$ with $r_1=wr$, $r_2=(1-w)r$ and
$w=\rho\|m\|/(\rho\|m\|+\beta)$. Put $\Delta=r_1m^\top/\|m\|^2$ and
$b=r_2$. Then $\|\Delta\|=\|r_1\|/\|m\|\le\rho$, $\|b\|\le\beta$, and
$(A'-\Delta)m+\tilde g-b=r-r_1-r_2=0$. For $A=A'-\Delta$, the
eigenvalues of $A'-t\Delta$, $t\in[0,1]$, move continuously and none can
reach the imaginary axis, since $\|t\Delta\|<r_{\mathbb C}(A')$ means
$A'-t\Delta-i\omega I$ is invertible for every real $\omega$ (Hinrichsen
and Pritchard, 1986). So $A$ is Hurwitz, $g=\tilde g-b=-Am\ne0$, and
$M(A,g)=m$. ◻

</div>

Part (a) is the normwise backward-error theorem of Rigal and Gaches
(1967): $m$ solves a system within $\rho$ and $\beta$ of $(A',\tilde g)$
exactly when its residual is at most $\rho\|m\|+\beta$; Oettli and
Prager (1964) give the componentwise form. When $\beta=0$ and $\xi<1$,
$S$ is an ellipsoid of relative diameter at most $2\xi/(1-\xi^2)$.
Calafiore and El Ghaoui (2004) bound such sets by ellipsoids for a
perturbation bounded jointly in $[\Delta\ b]$, which gives the set
$\{m:\|A'm+\tilde g\|\le\rho\|(m,1)\|\}$; with separate bounds on
$\Delta$ and $b$, as here, $S$ is a different set and is not an
ellipsoid when $\beta>0$. I give (b) because the route theorems reuse
it, and (d) because without it the claim that a size bound leaves every
point of the ball admissible would be unproved. Part (d) says that a
size bound below the stability radius narrows the gauge to $S$ and no
further. For a non-normal $A'$ the stability radius can be far below
$\sigma$, and between the two I have only the outer bound.

# One criterion for every route

A route is any further information. I model it as a map from the
unknowns to the distribution of the extra data. Let
$\varphi = (\theta,\eta)\in\Phi$, an open subset of $\mathbb{R}^d$,
collect the pre-alteration system and every nuisance quantity of the
route (a gain, an intercept, a growth rate, a cohort parameter). Let
$\mu:\Phi\to\mathbb{R}^N$ be the noise-free value of all data, the
altered system included, and $\bar M(\varphi) = M(\theta)$ the reference
written as a function of all unknowns.

<div id="thm:local" class="theorem">

**Theorem 5** (Local identification). *Let $\mu$ and $\bar M$ be
continuously differentiable and let the Jacobian $D\mu$ have constant
rank on a neighbourhood $U$ of $\varphi^*$. Shrink $U$ so that, by the
constant rank theorem, $Z=\mu^{-1}(\mu(\varphi^*))\cap U$ is a single
connected embedded submanifold. Call the reference *locally identified*
at $\varphi^*$ if $\varphi\in U$ and $\mu(\varphi)=\mu(\varphi^*)$ imply
$\bar M(\varphi)=\bar M(\varphi^*)$, that is, if $\bar M$ is constant on
$Z$. This holds if and only if
$$\ker D\mu(\varphi)\subseteq \ker D\bar M(\varphi)\quad\text{for every }\varphi\in Z.$$
At $\varphi^*$ the condition says that every row of $D\bar M(\varphi^*)$
lies in the row space of $D\mu(\varphi^*)$; it is necessary for
identification by any route.*

</div>

<div class="proof">

*Proof.* In constant-rank coordinates $Z$ is a coordinate slice, so it
is connected and its tangent space at $\varphi$ is $\ker D\mu(\varphi)$.
A continuously differentiable function is constant on a connected
manifold if and only if its derivative vanishes on every tangent space.
Necessity at $\varphi^*$: if some $v\in\ker D\mu(\varphi^*)$ had
$D\bar M(\varphi^*)v\neq0$, then $\bar M$ would change along a curve in
$Z$ with initial velocity $v$. The row-space statement is the dual of
the kernel inclusion. ◻

</div>

This is Rothenberg’s (1971) criterion written for a target that is a
function of the parameters rather than the parameters themselves.
Rothenberg states it at a regular point for the parameters; the
extension to a function of them, with the condition checked along the
level set $Z$, is standard, and it is the form used in the structural
identifiability of dynamical models (Bellman and Åström, 1970; Walter
and Pronzato, 1997). Its use here is that it turns
Theorem <a href="#thm:gauge" data-reference-type="ref"
data-reference="thm:gauge">3</a> into a test: the gauge directions are
$\ker D\mu$, and a route works exactly when it kills every gauge
direction along which the reference moves.

<div id="thm:info" class="theorem">

**Theorem 6** (Efficient information). *Let the data be
$y\sim N(\mu(\varphi),\Sigma)$, write $\varphi = (\psi,\nu)$ with a
scalar $\psi$ and nuisance $\nu$, and let
$J_\psi = \partial\mu/\partial\psi$, $J_\nu = \partial\mu/\partial\nu$,
$\tilde J = \Sigma^{-1/2}J$. The information for $\psi$ after the
nuisance is accounted for is
$$I^{\mathrm{eff}}_\psi = \bigl\|(I-P_{\tilde J_\nu})\tilde J_\psi\bigr\|^2 ,$$
where $P_{\tilde J_\nu}$ is the orthogonal projector onto the column
space of $\tilde J_\nu$. Any locally unbiased estimator has
$\operatorname{Var}\hat\psi\ge 1/I^{\mathrm{eff}}_\psi$. If
$\Sigma=s^2 I$ and $\nu$ is scalar,
$I^{\mathrm{eff}}_\psi = \|J_\psi\|^2\sin^2\angle(J_\psi,J_\nu)/s^2$. If
$I^{\mathrm{eff}}_\psi=0$, that is if $\tilde J_\psi$ lies in the column
space of $\tilde J_\nu$, no locally unbiased estimator of $\psi$ with
finite variance exists.*

</div>

<div class="proof">

*Proof.* The Fisher information is $\tilde J^\top\tilde J$. The bound
for $\psi$ is the inverse of the Schur complement
$\tilde J_\psi^\top\tilde J_\psi - \tilde J_\psi^\top\tilde J_\nu(\tilde J_\nu^\top\tilde J_\nu)^{+}\tilde J_\nu^\top\tilde J_\psi = \tilde J_\psi^\top(I-P_{\tilde J_\nu})\tilde J_\psi$,
which is the Frisch-Waugh-Lovell form (Frisch and Waugh, 1933; Lovell,
1963). The two-column case is the identity
$\|x\|^2-(x^\top u)^2/\|u\|^2 = \|x\|^2\sin^2\angle(x,u)$. When the
Schur complement is zero, $\tilde J_\psi$ lies in the column space of
$\tilde J_\nu$; then no $w$ satisfies $\tilde J^\top w=e_\psi$, so the
gradient $e_\psi$ of $\psi$ is outside the range of the information
matrix and no locally unbiased estimator with finite variance exists
(Stoica and Marzetta, 2001). ◻

</div>

Theorem <a href="#thm:info" data-reference-type="ref"
data-reference="thm:info">6</a> is the precision side of
Theorem <a href="#thm:local" data-reference-type="ref"
data-reference="thm:local">5</a>. Information about the reference is the
squared length of its loading after the nuisance loadings have been
projected out. When the nuisance can imitate the reference’s signature
exactly, the information is zero however many data there are and however
precise each one is. That one statement covers the negative results
below: the gauge of a single observation, the loss of memory information
past the horizon
(Theorem <a href="#thm:kernel" data-reference-type="ref"
data-reference="thm:kernel">11</a>(d)), and the flat-path failure with a
free read-out intercept
(Theorem <a href="#thm:kernel" data-reference-type="ref"
data-reference="thm:kernel">11</a>(b)).

<div id="prop:omit" class="proposition">

**Proposition 7** (Misspecified nuisance). *Let
$y = X\varphi + d\,\eta + \varepsilon$ with $E\varepsilon=0$ and $X$ of
full column rank, and let $\hat\varphi$ be least squares on $X$ alone.
Then $E\hat\varphi-\varphi = \eta\,(X^\top X)^{-1}X^\top d$. For a
target coordinate $\psi=e^\top\varphi$ the bias is $\eta$ times the
coefficient on the target column in the regression of $d$ on $X$.*

</div>

<div class="proof">

*Proof.* $E\hat\varphi = (X^\top X)^{-1}X^\top(X\varphi + d\eta)$. ◻

</div>

A nuisance that the model omits biases the reference by the share of it
that looks like the reference. A slow drift of a read-out intercept, for
example, is nearly collinear with the pre-alteration loading of a memory
marker and passes into the estimate almost in full.

# Route 1: the unit’s own later data

Route 1 uses nothing but the unit. I call recovery by Route 1 alone
*strict recovery*. It comes in two forms: the altered system observed
more than once while the alteration grows, and memory units that still
carry exposure from before the alteration.

#### Use when.

The unit can be observed after the alteration began, and the rule that
links those observations to $m_0$ is known in advance. Route 1 is the
only route when no pre-alteration value of the unit was recorded and no
comparable unit can be assumed exchangeable with it. Each form has its
own use case.

- *Drift with an anchor*
  (Theorem <a href="#thm:drift" data-reference-type="ref"
  data-reference="thm:drift">8</a>): the alteration is still growing,
  the unit can be observed at two or more times while it grows, the
  directions of growth are fixed, and either the growth law and its
  start are known, or the law is known up to one parameter (its start,
  say) and there are three or more visits. With one old coordinate
  instead, it becomes the pair of Routes 1 and 3.

- *Memory units*
  (Theorems <a href="#thm:angle" data-reference-type="ref"
  data-reference="thm:angle">9</a>
  and <a href="#thm:kernel" data-reference-type="ref"
  data-reference="thm:kernel">11</a>): some part of the unit turns over
  slowly and still carries exposure from before the alteration, with a
  known turnover kernel, and the post-alteration driver varies. Use it
  before the memory horizon $L$; after it, the route is closed.

- *Shared-gain tracer*
  (Theorem <a href="#thm:stamp" data-reference-type="ref"
  data-reference="thm:stamp">12</a>): a sample of the unit can be read
  twice in one measurement run, or a marker with a known post-alteration
  loading can be introduced, so that an unknown gain is common to both
  readings.

- *Invariants*
  (Section <a href="#sec:invariants" data-reference-type="ref"
  data-reference="sec:invariants">5.3</a>): the unit holds a store that
  the alteration cannot reach, such as a conserved quantity, a quantity
  with a measured balance, a clock of known rate or a closed sample,
  loaded by the reference in a known way. Use it when the alteration
  happened long ago, past every memory horizon, or when the unit can be
  observed only once.

Do not use Route 1 when the rule itself is uncertain and nothing else is
available to check it
(Theorem <a href="#thm:r1alone" data-reference-type="ref"
data-reference="thm:r1alone">40</a>(c)).

## Drift with an anchor

<div id="as:D" class="assumption">

**Assumption 4** (D, drift along fixed directions). For time $s\ge0$
since the alteration began, $A'(s) = A+\sum_{j=1}^r\phi_j(s)G_j$ and
$\tilde g(s) = g+\sum_{j=1}^r\phi_j(s)h_j$, with $\phi_j(0)=0$ and
$A'(s)$ Hurwitz. Visits at $0<s_1<\dots<s_K$ identify $A'(s_k)$ and
$\tilde g(s_k)$.

</div>

<div id="thm:drift" class="theorem">

**Theorem 8** (Recovery from drift). *Under D, let $\Phi_{\mathrm{inc}}$
be the $(K-1)\times r$ matrix of increments $\phi_j(s_k)-\phi_j(s_1)$.*

1.  *If $\mathop{\mathrm{rank}}\Phi_{\mathrm{inc}} = r$, the vectors
    $\ell$ that annihilate every increment
    $[A'(s_k)-A'(s_1),\ \tilde g(s_k)-\tilde g(s_1)]$ are exactly those
    with $\ell^\top G_j=0$ and $\ell^\top h_j=0$ for all $j$, and each
    gives an exact equation $\ell^\top(A'(s_k)m_0+\tilde g(s_k))=0$.
    Such $\ell$ exist only if the matrices $[G_j\ h_j]$ share a nonzero
    left null vector, which fails for a generic full-rank $G_1$; (a)
    recovers anything only when the alteration is confined to a proper
    subspace.*

2.  *Let $r=1$, $[G_1\ h_1]\ne0$ and $\phi(s_2)\ne\phi(s_1)$, and write
    $G=A'(s_2)-A'(s_1)$, $h=\tilde g(s_2)-\tilde g(s_1)$ and
    $m(c) = -(A'(s_1)-cG)^{-1}(\tilde g(s_1)-ch)$. The visits determine
    $A'(s_1)$, $\tilde g(s_1)$, $G$, $h$ and the ratios
    $\varrho_k=(\phi(s_k)-\phi(s_1))/(\phi(s_2)-\phi(s_1))$, $k\ge3$,
    and nothing more. The identified set is $\{m(c):\ c\in\mathcal C\}$,
    where $\mathcal C$ is the set of values
    $\phi(s_1)/(\phi(s_2)-\phi(s_1))$ over the growth laws the model
    allows that reproduce every $\varrho_k$ and make $A'(s_1)-cG$
    Hurwitz and $\tilde g(s_1)-ch\ne0$. So $m_0$ is identified if and
    only if $m(\cdot)$ is constant on $\mathcal C$, in particular if
    $\mathcal C$ is one point.*

3.  *What fixes $c$ is knowledge of the growth law.*

    1.  *A known law with a known start fixes it from two visits: for
        $\phi(s)=s^\alpha$, $c = s_1^\alpha/(s_2^\alpha-s_1^\alpha)$ and
        $m_0 = m(c)$.*

    2.  *A law known up to a scale and one parameter $\zeta$, such as an
        unknown start $d$ with $s_k=t_k+d$ for observed times $t_k$, or
        an unknown exponent, fixes it from three visits when the ratio
        $\varrho_3(\zeta)$ is injective in $\zeta$.*

    3.  *A law that is linear in elapsed time, with an unknown start,
        leaves $c$ free whatever the number of visits, and so does a law
        known only to be increasing.*

    4.  *One recorded coordinate $v=e_i^\top m_0$, a Route 3 record,
        restricts $c$ to the roots of a polynomial of degree at most
        $p$: at most $p$ candidates unless it holds identically, and
        identification when exactly one root lies in $\mathcal C$.*

4.  *With $K\ge r+2$ visits, D predicts that the increments span an
    $r$-dimensional space, so the residual of the best rank-$r$ fit
    tests D on the unit’s own data.*

5.  *With times $s_k$ measured from a known start, if each visit departs
    from the straight line through the pre-alteration pair by at most
    $\varsigma_A$ in $A'$ and $\varsigma_g$ in $\tilde g$, the
    least-squares intercept $(\hat A,\hat g)$ has
    $\|\hat A-A\|\le\|w\|_1\varsigma_A$ and
    $\|\hat g-g\|\le\|w\|_1\varsigma_g$, where
    $w = e_1^\top(X^\top X)^{-1}X^\top$ are the intercept weights of the
    design with rows $(1,s_k)$; then
    Proposition <a href="#prop:master" data-reference-type="ref"
    data-reference="prop:master">2</a>(b) bounds the error in $m_0$.*

</div>

<div class="proof">

*Proof.* (a) Each increment equals
$\sum_j(\Phi_{\mathrm{inc}})_{kj}[G_j,h_j]$, so a preserved $\ell$
annihilates it. Conversely, with $x_j=\ell^\top[G_j,h_j]$ the condition
is $X\Phi_{\mathrm{inc}}^\top=0$ for $X=[x_1,\dots,x_r]$, and
$\Phi_{\mathrm{inc}}^\top$ has full row rank, so $X=0$. Then
$\ell^\top(A'(s)m_0+\tilde g(s)) = \ell^\top(Am_0+g)+\sum_j\phi_j(s)\ell^\top(G_jm_0+h_j)=0$.
(b) Write $\phi_k=\phi(s_k)$. The data are $A'(s_k)=A+\phi_kG_1$ and
$\tilde g(s_k)=g+\phi_kh_1$. They determine $A'(s_1)$, $\tilde g(s_1)$
and the increments $(\phi_k-\phi_1)[G_1,h_1]$; since $[G_1,h_1]\ne0$
every increment is a known multiple $\varrho_k$ of the first,
$[G,h]=(\phi_2-\phi_1)[G_1,h_1]$. Conversely, any $(A,g,G_1,h_1,\phi)$
with $A+\phi_1G_1=A'(s_1)$, $g+\phi_1h_1=\tilde g(s_1)$,
$(\phi_2-\phi_1)[G_1,h_1]=[G,h]$ and the same ratios reproduces every
visit, and for it $(A,g)=(A'(s_1)-cG,\ \tilde g(s_1)-ch)$ with
$c=\phi_1/(\phi_2-\phi_1)$. An admissible $\theta$ needs $A$ Hurwitz and
$g\ne0$, so the fibre is indexed by $\mathcal C$ and the identified set
is its image under $m(\cdot)$. (c)(i) is substitution. (ii)
$\varrho_3(\zeta)$ is observed; injectivity fixes $\zeta$, hence $\phi$
up to the scale that $c$ does not depend on. (iii) For
$\phi(s)=\gamma s$ with $s_k=t_k+d$, $\varrho_k=(t_k-t_1)/(t_2-t_1)$ for
every $d$, while $c=(t_1+d)/(t_2-t_1)$ moves with $d$. For a law known
only to be increasing, put $\phi(s_1)=a$ and $\phi(s_k)=a+\varrho_k$
(with $\varrho_2=1$): every $a>0$ gives an increasing law with the
observed ratios, and $c=a$. (iv) Cramer’s rule writes
$m(c) = -\mathrm{adj}(A'(s_1)-cG)(\tilde g(s_1)-ch)/\det(A'(s_1)-cG)$;
the adjugate has entries of degree at most $p-1$ in $c$ and the forcing
is affine, so $e_i^\top m(c) = v$ clears to degree at most $p$. (d)
Under D the increments are $\Phi_{\mathrm{inc}}$ times fixed directions.
(e) The intercept weights reproduce any straight line, so deviations
enter with total weight at most $\|w\|_1$. ◻

</div>

In terms of Theorem <a href="#thm:local" data-reference-type="ref"
data-reference="thm:local">5</a>, D cuts the gauge of
Theorem <a href="#thm:gauge" data-reference-type="ref"
data-reference="thm:gauge">3</a> to the one-parameter curve $m(c)$, and
knowledge of the growth law decides whether the last direction is
closed. An unknown start is not fatal in itself: with a nonlinear law
known up to its start, the ratio of increments over three visits pins
the start, because the law bends by a different amount for each start.
What is fatal is a law with nothing to bend, linear in time, or a law
about which nothing beyond monotonicity is assumed; then the start or
the scale is a nuisance with exactly the signature of $c$, and more
visits do not help. For $r>1$, part (a) is the only general result I
have; the analogue of (b) is open.

## Memory units

A memory unit is any measured quantity that integrates the unit’s driver
over a window extending back before the alteration: a long-lived
product, a slowly turned-over pool, a segment of an archive. The
quantity of interest is now a scalar driver level $x_0$ before the
alteration (one coordinate of $m_0$, or a functional of it).

<div id="thm:angle" class="theorem">

**Theorem 9** (Rank condition and angle law). *Let units $j=1,\dots,n$
give $y_j = \kappa(a_jx_0+a'_j)+\varepsilon_j$, with known
pre-alteration loadings $a\in\mathbb{R}^n$, known post-alteration
loadings $a'\in\mathbb{R}^n$, an unknown gain $\kappa\neq0$ and
$\varepsilon\sim N(0,s^2I)$.*

1.  *$x_0$ is identified at every value of $(\kappa,x_0)$ if and only if
    $a$ and $a'$ are linearly independent.*

2.  *If $a=ca'$, the data depend on $(\kappa,x_0)$ only through
    $\kappa(cx_0+1)$, and the curve
    $\{(\kappa,x_0):\kappa(cx_0+1)=\text{const}\}$ fits equally well;
    $a=0$ is the case $c=0$. Then $x_0$ is not identified unless
    $cx_0+1=0$, where the noise-free data vanish. If $a'=0$, the data
    depend only on $\kappa x_0$, and $x_0$ is not identified.*

3.  *If $a$, $a'$ are independent and $x_0\neq0$, with
    $\cos\vartheta = a^\top a'/(\|a\|\|a'\|)$ and the signed sizes
    $S_{\mathrm{pre}} = \kappa x_0\|a\|$ and
    $S_{\mathrm{post}} = \kappa\|a'\|$, every locally unbiased estimator
    satisfies
    $$\frac{\operatorname{Var}\hat x_0}{x_0^2}\ \ge\ \frac{s^2}{\sin^2\vartheta}\left(\frac1{S_{\mathrm{pre}}^2}+\frac1{S_{\mathrm{post}}^2}+\frac{2\cos\vartheta}{S_{\mathrm{pre}}S_{\mathrm{post}}}\right).$$
    The ratio of least-squares coefficients attains it to first order in
    $s$; that ratio has no finite variance, because its denominator is
    Gaussian, so the bound describes its delta-method variance, which is
    what a Monte Carlo variance approaches when the denominator is many
    standard errors from zero.*

*For a vector target, $y = \kappa(A_{\mathrm{pre}}x_0+a')$, the
condition in (a) becomes full column rank of $[A_{\mathrm{pre}}\ a']$.*

</div>

<div class="proof">

*Proof.* Write $\alpha=\kappa x_0$, $\beta=\kappa$, so
$y = \alpha a+\beta a'+\varepsilon$ is linear in $(\alpha,\beta)$,
identified exactly when $X=[a\ a']$ has rank 2, and then
$x_0=\alpha/\beta$. If $a=ca'$, only $\alpha c+\beta$ enters; if $a'=0$,
only $\alpha$. For (c), the information for $(\alpha,\beta)$ is
$X^\top X/s^2$, whose inverse is
$s^2(\|a\|^2\|a'\|^2\sin^2\vartheta)^{-1}\left(\begin{smallmatrix}\|a'\|^2&-a^\top a'\\-a^\top a'&\|a\|^2\end{smallmatrix}\right)$.
With gradient $(1/\beta,-\alpha/\beta^2)$ of $\alpha/\beta$, the bound
is
$s^2(\|a\|^2\|a'\|^2\sin^2\vartheta)^{-1}(\|a'\|^2/\beta^2+2\alpha a^\top a'/\beta^3+\alpha^2\|a\|^2/\beta^4)$;
dividing by $x_0^2=\alpha^2/\beta^2$, which needs $x_0\ne0$, gives the
display. ◻

</div>

The ratio estimator in (c) is the classical ratio of two normal
coefficients, whose exact confidence sets are Fieller’s (1954); the
angle law is its delta-method variance written in the geometry of the
loadings.

<div id="cor:orth" class="corollary">

**Corollary 10** (Orthogonal loadings are optimal). *If the loadings are
non-negative, as exposures are, and
$S_{\mathrm{pre}}S_{\mathrm{post}}>0$ (baseline and gain of the same
sign), then $\cos\vartheta\in[0,1)$ and for fixed $S_{\mathrm{pre}}$ and
$S_{\mathrm{post}}$ the bound of
Theorem <a href="#thm:angle" data-reference-type="ref"
data-reference="thm:angle">9</a>(c) is strictly increasing in
$\cos\vartheta$. It is smallest when the loadings are orthogonal: some
units carry only pre-alteration exposure and the others only
post-alteration exposure.*

</div>

<div class="proof">

*Proof.* The numerator increases and the positive denominator
$1-\cos^2\vartheta$ decreases as $\cos\vartheta$ increases on $[0,1)$. ◻

</div>

The next result specialises to a memory that is a convolution of the
driver, which is the general form of any turned-over pool.

<div id="thm:kernel" class="theorem">

**Theorem 11** (Kernel memory and its horizon). *Let
$y(t) = c+\kappa\int_0^\infty k(u)\,x(t-u)\,du+\varepsilon(t)$, with
$k\ge0$, $\int k=1$, an unknown intercept $c$ and gain $\kappa\ne0$, and
a driver with $x(u)=x_0$ for $u<0$ and $x(u)$ measured for $u\ge0$.
Draws at times $t_1,\dots,t_n\ge0$ after the alteration have i.i.d.
$N(0,s^2)$ errors. Define the pre-alteration share
$\bar K(t)=\int_t^\infty k$ and the post-alteration exposure
$P(t)=\int_0^t k(u)x(t-u)\,du$, and stack them over the draws.*

1.  *$y(t_j) = c+\kappa x_0\bar K(t_j)+\kappa P(t_j)$, and $x_0$ is
    identified at every value if and only if $\mathbf 1$, $\bar K$ and
    $P$ are linearly independent. If they are dependent, $x_0$ is
    identified at one value at most. With $c$ known, the condition is
    that $\bar K$ and $P$ are independent
    (Theorem <a href="#thm:angle" data-reference-type="ref"
    data-reference="thm:angle">9</a>).*

2.  **Flat path.* If $x(u)=x_1$ for all $u\ge0$, then
    $P = x_1(\mathbf 1-\bar K)$, and with $c$ free $x_0$ is not
    identified, whatever $n$ and $s$, unless $x_0=x_1$. In that one case
    the post-alteration driver already shows the reference, and the
    memory adds nothing.*

3.  **Precision falls with the share.* Every unbiased estimator has
    $\operatorname{Var}\hat x_0\ge s^2/(\kappa^2\|\bar K\|^2)\ge s^2/(\kappa^2 n\,\bar K(t_{\min})^2)$.*

4.  **Horizon.* If $k$ vanishes beyond $L$, then $\bar K(t)=0$ for
    $t\ge L$, and draws taken only after $L$ carry no information about
    $x_0$.*

*Two kernels recur. For a pool of uniformly aged elements with fixed
lifespan $L$ whose read-out *accumulates* the driver over each element’s
life, $k(u)=(2/L)(1-u/L)$ on $[0,L]$ and $\bar K(t)=(1-t/L)^2$; for a
*snapshot* read-out, in which each element records the driver at its
birth, $k=1/L$ on $[0,L]$ and $\bar K(t)=1-t/L$. For first-order
turnover at rate $\lambda$, $\bar K(t)=e^{-\lambda t}$, so the variance
bound in (c) grows like $e^{2\lambda t}$ and the standard error like
$e^{\lambda t}$.*

</div>

<div class="proof">

*Proof.* (a) Split the integral at $u=t$: the part $u>t$ sees $x_0$ and
has weight $\bar K(t)$. In the parameters $(c,\kappa x_0,\kappa)$ the
model is linear with columns $\mathbf 1$, $\bar K$, $P$, and $x_0$ is a
ratio of two coefficients, so it is identified at every value exactly
when the three columns are independent. If
$\lambda_1\mathbf 1+\lambda_2\bar K+\lambda_3P=0$ with $\lambda\ne0$,
then $(\lambda_2,\lambda_3)\neq0$ because $\mathbf 1\neq 0$; the data
are unchanged along $(c,\kappa x_0,\kappa)+t\lambda$, and
$x_0(t) = (\kappa x_0+t\lambda_2)/(\kappa+t\lambda_3)$ is constant only
if $(\kappa x_0,\kappa)$ is parallel to $(\lambda_2,\lambda_3)$, which
fixes $x_0=\lambda_2/\lambda_3$. (b)
$P(t) = x_1\int_0^t k = x_1(1-\bar K(t))$, so
$x_1\mathbf 1-x_1\bar K-P=0$, and by (a) the only value at which $x_0$
is identified is $\lambda_2/\lambda_3 = x_1$. (c) In the parameters
$(c,x_0,\kappa)$ the derivative of the mean in $x_0$ is $\kappa\bar K$,
and by Theorem <a href="#thm:info" data-reference-type="ref"
data-reference="thm:info">6</a> the efficient information is at most its
squared length over $s^2$. $\bar K$ is non-increasing, so
$\|\bar K\|^2\le n\bar K(t_{\min})^2$. (d) is immediate. For the
kernels: an element of age $v$, uniform on $[0,L]$, that accumulates has
seen the driver at lag $u$ for every $u<v$, so
$k(u)\propto P(v>u)=1-u/L$; a snapshot element saw only lag $v$, so $k$
is the density of $v$. The shares are direct integrals. ◻

</div>

The model is a distributed-lag model in the sense of econometrics
(Almon, 1965), and (b) is collinearity of a constant input with the
intercept. Part (b) is worth stating in words. A memory that integrates
the driver cannot recover the old level if, after the alteration, the
driver sits at a new constant level and the read-out has a free
intercept, because the old level and the new one then enter in a fixed
proportion. The driver must move after the alteration, and the
information comes from where it moves relative to $x_0$, not from how
far.

The angle law suggests making the loadings orthogonal on purpose. The
simplest construction uses two units that share every unknown factor.

<div id="thm:stamp" class="theorem">

**Theorem 12** (Shared gain cancels). *Let
$y_1=\kappa(a_1x_0+a'_1)(1+e_1)$ and $y_2=\kappa a'_2(1+e_2)$, with
known $a_1\ne0$, $a'_1$, $a'_2\neq0$, an unknown common factor
$\kappa\ne0$ (any product of a unit gain and a measurement gain shared
by both units) and relative errors $e_1$, $e_2$. Then
$$\hat x_0 = \frac{a'_2\,y_1/y_2 - a'_1}{a_1}$$ equals $x_0$ for every
$\kappa$ when $e_1=e_2=0$. To first order in independent errors of
standard deviations $v_1$, $v_2$,
$\operatorname{Var}(\hat x_0)/x_0^2 = (1+a'_1/(a_1x_0))^2(v_1^2+v_2^2)$.*

</div>

<div class="proof">

*Proof.* $y_1/y_2 = (a_1x_0+a'_1)(1+e_1)/(a'_2(1+e_2))$, so
$\hat x_0 = x_0+(x_0+a'_1/a_1)\{(1+e_1)/(1+e_2)-1\}$, and
$(1+e_1)/(1+e_2)-1 = e_1-e_2+O(e^2)$. ◻

</div>

Theorem <a href="#thm:stamp" data-reference-type="ref"
data-reference="thm:stamp">12</a> is the internal standard, or standard
addition, of analytical chemistry (Harris, 2015) carried out in time on
the unit’s own material: a unit loaded mostly before the alteration and
a unit loaded only after it, measured together, so that every
multiplicative unknown divides out. When $a'_1=0$ the loadings $(a_1,0)$
and $(0,a'_2)$ are orthogonal, and the construction is the
$\vartheta=90^\circ$ optimum of
Corollary <a href="#cor:orth" data-reference-type="ref"
data-reference="cor:orth">10</a>, with a multiplicative instead of an
additive error model; when $a'_1\ne0$ the angle is below $90^\circ$. The
price is visible in the variance: the relative error grows with the
share $a'_1/(a_1x_0)$ of post-alteration exposure that leaks into the
first unit. If the first unit is a sample closed before the alteration,
it is a record, and the construction is the pair of Routes 1 and 3
(Remark <a href="#rem:partition" data-reference-type="ref"
data-reference="rem:partition">42</a>); if both units are read from the
unit’s present material, it is Route 1.

## Invariants: why some Route 1 items do not fade

Theorem <a href="#thm:kernel" data-reference-type="ref"
data-reference="thm:kernel">11</a> shows that a memory loses its
information at a horizon, and the gauge shows that the altered
equilibrium has almost none to begin with. This subsection asks whether
some quantity of the unit can carry the reference past both barriers,
and what it must satisfy. I call such a quantity an *invariant*. A store
still inside the unit is exposed to the altered dynamics, even if they
leave it unchanged, so an invariant read today is a Route 1 item by the
convention of Remark <a href="#rem:partition" data-reference-type="ref"
data-reference="rem:partition">42</a>; a sample closed before the
alteration is a record and belongs to Route 3. What it adds is a
mechanism: it explains why some Route 1 items keep their information
indefinitely and others lose it at the horizon, and it shows that every
strict recovery from present data works through one.

#### Extended state.

I keep A1, A2 and A3 for the regulated state $m\in\mathbb{R}^p$ and add
*stores*: quantities the regulated dynamics ignore or change slowly,
such as a pool of long-lived elements, a reservoir, a closed sample or
the amount of a tracer. The full state is
$z=(m,w)\in\mathbb{R}^{p+p_w}$. Before the alteration it is
$z_0=(m_0,w_0)$, with the stores loaded by the reference through a known
map, $w_0=W(m_0,\eta)$, and a nuisance $\eta$ (a gain, an offset, a
partition coefficient). For $t\ge0$ the full state obeys
$\dot z=B_\gamma z+f_\gamma$ for an unknown $\gamma$ in an alteration
class $\Gamma$; its $m$-block is $A'$ with forcing $\tilde g$. Write
$\Phi^\gamma_t$ for the time-$t$ map, $Z_0$ for the set of admissible
pre-alteration states and $M(z_0)=m_0$ for the reference map. Data are
$y_i=h_i(z(t_i))+\varepsilon_i$ at times $t_i\ge0$, with any known
exogenous series such as measured inflows.

<div id="def:invariant" class="definition">

**Definition 13** (Invariant and loading). A map
$R:\mathbb{R}^{p+p_w}\to\mathbb{R}^k$ is an *invariant on $[0,T]$* for
$\Gamma$ if there are known invertible maps
$\psi_t:\mathbb{R}^k\to\mathbb{R}^k$, not depending on $\gamma$, with
$$R(\Phi^\gamma_t z)=\psi_t(R(z))\qquad\text{for all }\gamma\in\Gamma,\ z\in Z_0,\ t\in[0,T].$$
Its *loading* is the map $\rho$ with $R(z_0)=\rho(m_0,\eta)$. Three
cases recur: a *conservation law*, $\psi_t=\mathrm{id}$; a *balance
law*, $\psi_t(r)=r+J(t)$ with $J$ computed from measured fluxes; and a
*clock*, $\psi_t(r)=e^{\Lambda t}r$ for a known matrix $\Lambda$.

</div>

The definition asks for two things. The law $\psi_t$ must be the same
for every admissible alteration, so the alteration cannot reach the
invariant. And the loading must be known up to $\eta$, so the reference
wrote the invariant in a known way.

<div id="thm:invsuff" class="theorem">

**Theorem 14** (Recovery from an invariant). *Let $R$ be an invariant on
$[0,T]$ and let $r=R(z(t))$ be observed at some $t\in[0,T]$.*

1.  *If $\eta$ is known and $\rho(\cdot,\eta)$ is injective, then
    $m_0=\rho(\cdot,\eta)^{-1}(\psi_t^{-1}(r))$ for every
    $\gamma\in\Gamma$.*

2.  *If $\eta$ is unknown, $m_0$ is identified at every value if and
    only if $\rho(m_0,\eta)=\rho(m_0',\eta')$ implies $m_0=m_0'$.
    Locally this is
    Theorem <a href="#thm:local" data-reference-type="ref"
    data-reference="thm:local">5</a> with data map $\rho$.*

3.  *If $\psi_t(r)=e^{\Lambda t}r+c_t$, $r$ is measured with error of
    covariance $\Sigma$, and $\eta$ is known, the Fisher information for
    $m_0$ is
    $D_m\rho^\top e^{-\Lambda^\top t}\Sigma^{-1}e^{-\Lambda t}D_m\rho$.
    For a conservation or balance law it does not depend on $t$.*

</div>

<div class="proof">

*Proof.* (a) $\psi_t^{-1}(r)=R(z_0)=\rho(m_0,\eta)$, and
$\rho(\cdot,\eta)$ is invertible on its image. (b) The observation
determines $\rho(m_0,\eta)$ and nothing else about $(m_0,\eta)$,
whatever $\gamma$, so the fibre of the data is
$\{(m,\eta'):\rho(m,\eta')=\rho(m_0,\eta)\}$. (c)
$R(z_0)=e^{-\Lambda t}(r-c_t)$ is an affine image of the observation, so
the information for $R(z_0)$ is
$e^{-\Lambda^\top t}\Sigma^{-1}e^{-\Lambda t}$, and the chain rule
through $\rho$ gives the display. ◻

</div>

<div id="thm:invnec" class="theorem">

**Theorem 15** (Every strict recovery reads an invariant). *Let the
noise-free data be $D=H(z_0,\gamma)$. Suppose $m_0$ is identified at
every $(z_0,\gamma)\in Z_0\times\Gamma$, that is,
$H(z_0,\gamma)=H(z_0',\gamma')$ implies $M(z_0)=M(z_0')$. Then there is
a map $\mathcal T$ on the range of $H$ with
$\mathcal T(H(z_0,\gamma))=M(z_0)$ for all $z_0$ and $\gamma$. For data
at one time, $D=h(z(t))$, the map $R=\mathcal T\circ h$ is an invariant
at time $t$ with $\psi_t=\mathrm{id}$ on its range and loading $M$.
Equivalently, strict recovery fails if and only if two admissible
histories with different references produce the same data.*

</div>

<div class="proof">

*Proof.* Define $\mathcal T(D)=M(z_0)$ for any $(z_0,\gamma)$ with
$H(z_0,\gamma)=D$; identification says the value does not depend on the
pair chosen. Then
$R(\Phi^\gamma_tz_0)=\mathcal T(h(\Phi^\gamma_tz_0))=M(z_0)$ for every
$\gamma$, which is the invariant property with identity law and loading
$M$. The last sentence restates identification. ◻

</div>

Theorem <a href="#thm:invnec" data-reference-type="ref"
data-reference="thm:invnec">15</a> is close to a tautology, and that is
its use. It moves the burden of recovery from the mathematics to the
unit: any design succeeds exactly when it finds something in the data
that every admissible alteration leaves readable.

<div id="ex:noinv" class="example">

**Example 16** (A class with no invariant). Take $z=m$ with no stores,
observe the altered equilibrium, and let the forcing offset be free, as
in Theorem <a href="#thm:gauge" data-reference-type="ref"
data-reference="thm:gauge">3</a>(a). Its proof exhibits, for every
$m\ne0$, an admissible pre-alteration system with reference $m$ and the
same altered system. The data coincide, so by
Theorem <a href="#thm:invnec" data-reference-type="ref"
data-reference="thm:invnec">15</a> no invariant exists. The same happens
with stores whenever the class may add an unmeasured flux to them
(Example <a href="#ex:mass" data-reference-type="ref"
data-reference="ex:mass">26</a>).

</div>

<div id="thm:invlinear" class="theorem">

**Theorem 17** (Linear invariants). *Let
$L\in\mathbb{R}^{k\times(p+p_w)}$ have full row rank, let $\psi_t$ be
affine, and let the affine hull of $Z_0$ be $\mathbb{R}^{p+p_w}$. Then
$R(z)=Lz$ is an invariant on $[0,T]$ with $T>0$ if and only if there are
$\Lambda\in\mathbb{R}^{k\times k}$ and $j\in\mathbb{R}^k$, both
independent of $\gamma$, with
$$LB_\gamma=\Lambda L\quad\text{and}\quad Lf_\gamma=j\qquad\text{for every }\gamma\in\Gamma.$$
Then $\psi_t(r)=e^{\Lambda t}r+\int_0^te^{\Lambda(t-s)}j\,ds$.*

</div>

<div class="proof">

*Proof.* If the identities hold, $\frac{d}{dt}Lz=\Lambda(Lz)+j$, a
linear equation for $Lz$ alone with the stated solution. Conversely,
write $\psi_t(r)=\Psi_tr+c_t$. Since
$Lz(t)=Le^{B_\gamma t}z_0+L\int_0^te^{B_\gamma s}ds\,f_\gamma$, the
invariant property says that two affine functions of $z_0$ agree on
$Z_0$, hence everywhere, so $Le^{B_\gamma t}=\Psi_tL$ and
$L\int_0^te^{B_\gamma s}ds\,f_\gamma=c_t$. Full row rank gives
$\Psi_t=Le^{B_\gamma t}L^+$, differentiable in $t$. Differentiating at
$t=0$ gives $LB_\gamma=\Psi'_0L$ and $Lf_\gamma=c'_0$, and both are
fixed by the known $\psi_t$, so they do not depend on $\gamma$. ◻

</div>

When $Z_0$ is thinner, for instance $w_0=Km_0$, the two identities
remain sufficient, and the necessary form holds for $L$ restricted to
the affine hull of $Z_0$.

<div id="cor:conserve" class="corollary">

**Corollary 18** (Conservation and balance laws). *A row $\ell^\top z$
is conserved under every admissible alteration if and only if
$\ell^\top B_\gamma=0$ and $\ell^\top f_\gamma=0$ for every $\gamma$. It
obeys a balance law with known flux $j$ if instead
$\ell^\top f_\gamma=j$.*

</div>

<div id="cor:invhurwitz" class="corollary">

**Corollary 19** (The regulated state has no lasting invariant). *With
$z=m$ and $B_\gamma=A'$ Hurwitz: (a) no nonzero conservation law exists;
(b) for any linear invariant the eigenvalues of $\Lambda$ are
eigenvalues of $A'$, so $\psi_t$ contracts and the invariant fades at a
rate set by $A'$. A lasting invariant needs directions outside the
regulated dynamics, with zero or known rates, that the alteration does
not reach.*

</div>

<div class="proof">

*Proof.* (a) $A'$ is invertible. (b) If $\Lambda^\top u=\mu u$ with
$u\ne0$, then $A'^\top(L^\top u)=L^\top\Lambda^\top u=\mu L^\top u$, and
$L^\top u\neq0$ by full row rank. ◻

</div>

<div id="prop:leak" class="proposition">

**Proposition 20** (Leaky invariant). *Let $\ell^\top f_\gamma=0$ and
$\ell^\top B_\gamma=\epsilon_\gamma^\top$ with
$\|\epsilon_\gamma\|\le\epsilon$. Then
$|\ell^\top z(t)-\ell^\top z_0|\le\epsilon\int_0^t\|z(s)\|\,ds\le\epsilon\,t\sup_{s\le t}\|z(s)\|$,
so the band in which the conserved value is known grows with elapsed
time.*

</div>

<div class="proof">

*Proof.* $\frac{d}{dt}\ell^\top z=\epsilon_\gamma^\top z$; integrate and
apply Cauchy-Schwarz. ◻

</div>

<div id="thm:invhorizon" class="theorem">

**Theorem 21** (Horizon dichotomy). *Fix the alteration, so that $B$ and
$f$ are known; this can only help. Let $z_0$ depend differentiably on
$m_0$ with Jacobian $G=\partial z_0/\partial m_0$, observe
$y=Hz(t)+\varepsilon$ with $\varepsilon\sim N(0,s^2I)$, and let
$I_t=G^\top e^{B^\top t}H^\top He^{Bt}G/s^2$.*

1.  *If $B$ is Hurwitz with spectral abscissa $-\alpha<0$, then for
    every $\delta\in(0,\alpha)$ there is $C$ with
    $\|I_t\|\le C\|H\|^2e^{-2(\alpha-\delta)t}/s^2$.*

2.  *If the spectrum of $B$ lies in
    $\{0\}\cup\{\mathrm{Re}\,\lambda<0\}$ with $0$ semisimple, let the
    rows of $L_0$ span the left null space of $B$. Then
    $I_t\to I_\infty=G^\top\Pi^\top H^\top H\Pi G/s^2$, with
    $\Pi=\lim e^{Bt}=S_0L_0$ for some $S_0$ of full column rank. If $H$
    is injective, $I_\infty\ne0$ if and only if $L_0G\neq0$: some
    conservation law of the altered dynamics is loaded by the
    reference.*

*With the alteration unknown the information can only be smaller, and
the conservation law must be common to the class
(Corollary <a href="#cor:conserve" data-reference-type="ref"
data-reference="cor:conserve">18</a>).*

</div>

<div class="proof">

*Proof.* (a) $\|e^{Bt}\|\le Ce^{(-\alpha+\delta)t}$ and
submultiplicativity. (b) Write $B=S\,\mathrm{diag}(0_k,J_-)\,S^{-1}$ in
a Jordan basis, with $J_-$ Hurwitz. Then
$e^{Bt}\to S\,\mathrm{diag}(I_k,0)S^{-1}$, which equals $S_0L_0$ with
$S_0$ the first $k$ columns of $S$ and $L_0$ the first $k$ rows of
$S^{-1}$. Then $L_0B=0$, and as $0$ is semisimple the rows of $L_0$ span
the left null space. With $H$ injective, $I_\infty=0$ iff $\Pi G=0$ iff
$L_0G=0$. Unknown nuisance can only lower efficient information. ◻

</div>

So the information a unit keeps about its reference indefinitely is the
information in its conserved quantities, and nothing else. A slow store
is an invariant that fades at its own rate; a conserved store does not
fade.

<div id="thm:invescape" class="theorem">

**Theorem 22** (What an invariant escapes). *Suppose an invariant $R$
with loading $\rho$ is observed together with the altered system.*

1.  **Gauge.* The identified set becomes
    $\{m\in I_\Gamma(\theta'):\ \rho(m,\eta)=\psi_t^{-1}(r)\}$, which is
    $\{m_0\}$ when $\eta$ is known and $\rho(\cdot,\eta)$ is injective.*

2.  **Horizon.* For a conservation or balance law the information about
    $m_0$ is the same at every $t$. For a scalar clock
    $r(t)=e^{-\lambda t}r_0$ measured with relative error $v$, the
    relative error of $e^{\lambda t}\hat r$ is $v$ at every $t$; only an
    additive noise floor brings back a horizon.*

3.  **Calibration.* Let scalar invariants be loaded as
    $R_j(z_0)=c+\kappa(a_jx_0+a'_j)$, $j=1,\dots,n$, with known $a,a'$
    and unknown $c$ and $\kappa\neq0$. Then $x_0$ is identified at every
    value if and only if $\mathbf 1$, $a$ and $a'$ are linearly
    independent, and with $c$ known if and only if $a$ and $a'$ are. One
    invariant, or a pooled one whose loadings are proportional over its
    read-outs, identifies nothing.*

</div>

<div class="proof">

*Proof.* (a) Intersect the identified set with the fibre of
Theorem <a href="#thm:invsuff" data-reference-type="ref"
data-reference="thm:invsuff">14</a>(a). (b)
Theorem <a href="#thm:invsuff" data-reference-type="ref"
data-reference="thm:invsuff">14</a>(c) with $\Lambda=0$; and
$e^{\lambda t}r(t)(1+e)=r_0(1+e)$. (c) The argument of
Theorem <a href="#thm:kernel" data-reference-type="ref"
data-reference="thm:kernel">11</a>(a) with columns $\mathbf 1$, $a$,
$a'$. ◻

</div>

Part (c) is the limit. An invariant cures forgetting; it does not cure
calibration. A conserved store read through a unit-specific gain is
still subject to the flat-path impossibility of
Theorem <a href="#thm:kernel" data-reference-type="ref"
data-reference="thm:kernel">11</a>(b). Three structures break
calibration, each by changing the data model: a *universal loading* with
no unit-specific constant, so that $\eta$ is known and
Theorem <a href="#thm:invsuff" data-reference-type="ref"
data-reference="thm:invsuff">14</a>(a) applies; a *shared gain* with an
invariant loaded only after the alteration, which is
Theorem <a href="#thm:stamp" data-reference-type="ref"
data-reference="thm:stamp">12</a>; and *element resolution*, which
follows.

<div id="thm:elements" class="theorem">

**Theorem 23** (Element resolution breaks the flat path). *Let elements
$e=1,\dots,n$ of ages $u_e$ at the present time be closed, each carrying
an accumulator and a clock,
$$A_e=c+\kappa\int_{t-u_e}^{t}x(s)\,ds,\qquad C_e=\omega u_e,$$ with
unknown offset $c$, gain $\kappa\neq0$ and clock rate $\omega>0$. Let
the driver be $x_0$ before the alteration and $x_1$ after it, with $x_1$
measured, and let the alteration lie a time $T$ before the present.
Then, with $C_T=\omega T$,
$$A_e=c+\beta_1\min(C_e,C_T)+\beta_0(C_e-C_T)_+,\qquad\beta_1=\kappa x_1/\omega,\ \beta_0=\kappa x_0/\omega,$$
and $x_0=x_1\beta_0/\beta_1$, free of $c$, $\kappa$ and $\omega$.*

1.  *With $C_T$ known, $x_0$ is identified at every value if and only if
    $\mathbf 1$, $\min(C,C_T)$ and $(C-C_T)_+$ are linearly independent;
    two distinct clock values on one side of $C_T$ and one strictly on
    the other suffice.*

2.  *With $C_T$ unknown, $x_0$ is identified at every value if at least
    two distinct clock values lie strictly on each side of $C_T$. When
    $x_0=x_1$ the kink is not identified, but $\beta_0/\beta_1=1$ still
    is.*

3.  *The pooled read-out $\sum_e\pi_eA_e$ with known weights, followed
    over time, is the kernel memory of
    Theorem <a href="#thm:kernel" data-reference-type="ref"
    data-reference="thm:kernel">11</a> with a flat path, and does not
    identify $x_0$ with $c$ free.*

</div>

<div class="proof">

*Proof.* An element sees $x_1$ for $\min(u_e,T)$ and $x_0$ for
$(u_e-T)_+$; substitute $u_e=C_e/\omega$. (a) The model is linear in
$(c,\beta_1,\beta_0)$ with the three columns. Rows $(1,C_1,0)$,
$(1,C_2,0)$ with $C_1<C_2\le C_T$ and $(1,C_T,C_3-C_T)$ with $C_3>C_T$
are independent; the mirror case is the same. (b) If $x_0\neq x_1$ the
noise-free points lie on a continuous broken line with one kink at $C_T$
and different slopes, and the two points on each side fix each line. A
different one-kink fit would have to place on one of its pieces three
points that are not collinear, two from one true segment and one from
the other, because a point beyond the kink lies off the extension of the
other segment when the slopes differ; or it keeps the same two lines and
hence the same kink at their intersection. If $x_0=x_1$ all points lie
on one line and $\beta_0=\beta_1$. (c) Averaging with known weights
gives $c+\kappa x_0\bar K(t)+\kappa P(t)$ with $P=x_1(1-\bar K)$ for the
flat path, which is
Theorem <a href="#thm:kernel" data-reference-type="ref"
data-reference="thm:kernel">11</a>(b). ◻

</div>

A pooled memory fails on a flat path because each read-out sees one
mixture of pre- and post-alteration exposure. Clocked elements turn one
mixture into many with different proportions, so the two loadings stop
being proportional and the gain divides out of a ratio of slopes.
Element resolution does not escape the horizon: elements born before the
alteration still turn over, and the window closes as $T$ approaches
their lifespan. The oldest instance of the structure is the isochron of
geochronology (Nicolaysen, 1961; Faure and Mensing, 2005).

<div id="prop:isochron" class="proposition">

**Proposition 24** (Common initial composition). *Let closed elements
$e=1,\dots,n$ each hold a stable species $S_e$ and a parent $P_e$ that
decays at a known rate $\lambda$ into a daughter $D_e$, with a shared
initial ratio $r_0=D_e(0)/S_e$. Then
$D_e(t)/S_e=r_0+(e^{\lambda t}-1)P_e(t)/S_e$, and $(r_0,t)$ is
identified, whatever the amounts $S_e$ and $P_e(0)$, if and only if at
least two elements have distinct $P_e(t)/S_e$.*

</div>

<div class="proof">

*Proof.* $P_e+D_e$ and $S_e$ are conserved in each closed element
(Corollary <a href="#cor:conserve" data-reference-type="ref"
data-reference="cor:conserve">18</a>) and $P_e(t)=e^{-\lambda t}P_e(0)$
is a clock, so $D_e(t)=D_e(0)+P_e(t)(e^{\lambda t}-1)$. Dividing by
$S_e$ gives a line in $P_e/S_e$ with intercept $r_0$ and slope
$e^{\lambda t}-1$, fixed by two distinct abscissae. ◻

</div>

<div id="cor:closure" class="corollary">

**Corollary 25** (Closure plus shared gain). *Let the kernel memory of
Theorem <a href="#thm:kernel" data-reference-type="ref"
data-reference="thm:kernel">11</a> be sampled at a time $t_c$ after the
alteration and the sample closed, so that $\dot w=0$. Its read-out is a
conservation law with loading $y_1=\kappa(\bar K(t_c)x_0+P(t_c))$, which
no longer fades. A second invariant formed only after the alteration and
read with the same gain gives $y_2=\kappa a'_2$. Then
$\hat x_0=(a'_2y_1/y_2-P(t_c))/\bar K(t_c)$ is exact for every $\kappa$,
with relative variance factor $(1+P(t_c)/(\bar K(t_c)x_0))^2$. The
loading depends on $t_c$, so an unknown $t_c$ makes $x_0$ and $t_c$
trade off along a curve
(Theorem <a href="#thm:invsuff" data-reference-type="ref"
data-reference="thm:invsuff">14</a>(b)).*

</div>

<div class="proof">

*Proof.* Corollary <a href="#cor:conserve" data-reference-type="ref"
data-reference="cor:conserve">18</a> with the loading the sample had at
$t_c$, then Theorem <a href="#thm:stamp" data-reference-type="ref"
data-reference="thm:stamp">12</a> with $a_1=\bar K(t_c)$ and
$a'_1=P(t_c)$. ◻

</div>

Closure escapes the horizon and the shared gain escapes calibration.
With the triangular kernel and $L=120$ time units, $t_c=2$, $x_0=6$ and
$x_1=9$, the variance factor is 1.11 for a sample closed at $t_c$, and
4.69 or 331 if the same sample is drawn 28 or 84 units later without
closure (Appendix A).

<div id="ex:mass" class="example">

**Example 26** (Mass balance, and how it fails). A regulated pool $m$
exchanges with a store $w$ that sat at partition $w_0=Km_0$ before the
alteration. After it the exchange rates $k_1$, $k_2$ are unknown and
arbitrary, and the only external flux enters $m$ and is measured:
$\dot m=-k_1m+k_2w+j(t)$, $\dot w=k_1m-k_2w$. The row $\ell=(1,1)$ has
$\ell^\top B=0$ and $\ell^\top f=j$, a balance law, so
$m_0=(m(t)+w(t)-\int_0^tj)/(1+K)$ for every pair of rates. With $K$
misspecified as $\hat K$ the relative error is $(1+K)/(1+\hat K)-1$,
which is calibration again. If the class also allows an unmeasured flux
$b$ into either pool, the estimate is shifted by $bt/(1+K)$, and with
$b$ free the class steers every reference to the same present totals, as
in Example <a href="#ex:noinv" data-reference-type="ref"
data-reference="ex:noinv">16</a>.

</div>

<div id="prop:contexts" class="proposition">

**Proposition 27** (Invariance across contexts). *Let the unit be
observed in contexts $k=1,\dots,K$, each identifying
$(A'_k,\tilde g_k)$, with a common reference and alterations
$M_k=[\Delta_k,\ b_k]$. Let $U$ be spanned column-wise by all $M_k$ and
$V$ by the increments $M_k-M_1$, which the data identify. Call a row
$\ell$ *invariant across contexts* if $\ell^\top V=0$ and *preserved* if
$\ell^\top U=0$. Preserved rows give the exact equations
$\ell^\top(A'_km_0+\tilde g_k)=0$ of Route 3. Every preserved row is
invariant across contexts, and the two sets coincide if and only if
$M_1\in V$. Otherwise an invariant row can carry a component of the
alteration common to all contexts, and its equation is biased by
$\ell^\top(\Delta_1m_0+b_1)$.*

</div>

<div class="proof">

*Proof.* $U=V+\mathop{\mathrm{span}}\{M_1\}$, so
$V^\perp\supseteq U^\perp$ with equality iff $M_1\in V$. For a preserved
$\ell$, $\ell^\top(A'_km_0+\tilde g_k)=\ell^\top(\Delta_km_0+b_k)=0$ by
Proposition <a href="#prop:master" data-reference-type="ref"
data-reference="prop:master">2</a>(a); for an invariant one the left
side equals $\ell^\top(\Delta_1m_0+b_1)$ for every $k$. ◻

</div>

Under Assumption D the alteration grows from zero along fixed
directions, so $M_1\in V$ holds exactly when the anchor of
Theorem <a href="#thm:drift" data-reference-type="ref"
data-reference="thm:drift">8</a> is available. Invariance across
contexts cannot by itself tell a law of the reference from a constant
part of the alteration.

<div class="center">

| Mechanism                                                                            | Escapes the horizon | Escapes calibration |
|:-------------------------------------------------------------------------------------|:--------------------|:--------------------|
| Conserved store, known loading                                                       | yes                 | yes                 |
| Conserved store, unit-specific gain                                                  | yes                 | no                  |
| Closure of a sample                                                                  | yes                 | no                  |
| Shared gain with a post-alteration invariant                                         | no                  | yes                 |
| Element resolution with a clock                                                      | no                  | yes                 |
| Closure plus shared gain (Corollary <a href="#cor:closure" data-reference-type="ref" 
 data-reference="cor:closure">25</a>)                                                  | yes                 | yes                 |

</div>

The gauge falls only where both columns read yes, because an invariant
with an unknown gain still leaves a curve of references
(Theorem <a href="#thm:invescape" data-reference-type="ref"
data-reference="thm:invescape">22</a>(c)). What stays out of reach: a
class that can steer two references to the same data
(Theorem <a href="#thm:invnec" data-reference-type="ref"
data-reference="thm:invnec">15</a>); calibration, unless one of the
three structures above is present; imperfect closure, at a cost growing
like $\epsilon t$
(Proposition <a href="#prop:leak" data-reference-type="ref"
data-reference="prop:leak">20</a>); an unknown closure time wherever the
loading depends on it; and elements that have turned over.

# Route 2: other units

Route 2 takes from a cohort of other units, each observed on both sides
of its own alteration, what later visits would have supplied: how the
alteration acts. Member $i$ gives $(A_i,g_i)$ and $(A'_i,\tilde g_i)$,
hence $\Delta_i$, $b_i$, the residual
$u_i = A'_i(m_{0,i}-m_{\mathrm a,i}) = \Delta_im_{0,i}+b_i$ and the
shift $\delta_i = m_{0,i}-m_{\mathrm a,i}$.

#### Use when.

Other units of the same class have been observed on both sides of their
own alteration, and the target unit can be treated as exchangeable with
them. Route 2 is the route for a unit with no pre-alteration record and
no usable later trajectory of its own. Its forms differ in what they
need:

- *Cohort-centred estimate and shrinkage*
  (Theorems <a href="#thm:centred" data-reference-type="ref"
  data-reference="thm:centred">28</a>
  and <a href="#thm:shrink" data-reference-type="ref"
  data-reference="thm:shrink">29</a>): only the altered system of the
  target is available, and an estimate of the cohort’s typical
  alteration is wanted. The cohort-centred estimate is exact when the
  alteration is common to all units; the general condition for any Route
  2 method to be exact is that $m_0$ be a function of $\theta'$ across
  the cohort (Lemma <a href="#thm:r2limit" data-reference-type="ref"
  data-reference="thm:r2limit">30</a>(a)).

- *Prior plus own data*
  (Proposition <a href="#thm:claimB" data-reference-type="ref"
  data-reference="thm:claimB">31</a>): the cohort supplies a prior and
  the target unit also has some data of its own that bear on $m_0$, too
  few for strict recovery. This is prior-assisted recovery. In the
  Gaussian case its gain can be computed before any data are collected;
  in general only its bound can.

- *Cohort-centred channel*
  (Proposition <a href="#prop:conformal" data-reference-type="ref"
  data-reference="prop:conformal">32</a>): a set with stated coverage is
  wanted rather than a point.

Do not use Route 2 when the target unit differs systematically from the
cohort, because exchangeability is its only premise.

The premise is exchangeability: the target unit and the members are
draws from one law, so the target’s change is drawn from the same law as
the members’.

<div id="thm:centred" class="theorem">

**Theorem 28** (Cohort-centred estimate). *Let $D$ and $\bar b$ be
centres of the cohort’s $\Delta_i$ and $b_i$, $A_c=A'-D$ invertible,
$\sigma_c=\sigma_{\min}(A_c)$, and $m_c=-A_c^{-1}(\tilde g-\bar b)$.*

1.  *Exactly, $A_c(m_0-m_c) = (\Delta-D)m_0+(b-\bar b)$. If
    $\|\Delta-D\|\le\varepsilon$ and $\|b-\bar b\|\le\beta_c$, then
    $\|m_0-m_c\|\le(\varepsilon\|m_0\|+\beta_c)/\sigma_c$, and
    $m_0\in S_c=\{m:\|A_cm+\tilde g-\bar b\|\le\varepsilon\|m\|+\beta_c\}$,
    a set of radius at most
    $(\varepsilon\|m_c\|+\beta_c)/(\sigma_c-\varepsilon)$ about $m_c$
    when $\varepsilon<\sigma_c$.*

2.  **A sufficient condition.* If the change is common, $\Delta=D$ and
    $b=\bar b$, then $m_c=m_0$ exactly. It is not necessary for Route 2
    to identify $m_0$:
    Lemma <a href="#thm:r2limit" data-reference-type="ref"
    data-reference="thm:r2limit">30</a>(a) gives the condition, and if,
    say, every unit has $A=-I$, $b=0$ and $\Delta_i=-d_iI$ with $d_i$
    varying, then $m_0=\tilde g$ is read off $\theta'$ exactly while
    $m_c\ne m_0$.*

</div>

<div class="proof">

*Proof.*
$A_cm_0+\tilde g-\bar b = (A+\Delta-D)m_0+g+b-\bar b = (\Delta-D)m_0+(b-\bar b)$
since $Am_0+g=0$; subtract $A_cm_c+\tilde g-\bar b=0$. The bounds follow
as in Proposition <a href="#prop:norm" data-reference-type="ref"
data-reference="prop:norm">4</a>(b), and (b) is the case of zero
right-hand side. ◻

</div>

The error of the cohort-centred estimate is exactly the unit’s own
departure from the cohort’s typical change. Route 2 removes the shared
part of the alteration and nothing else.

<div id="thm:shrink" class="theorem">

**Theorem 29** (Shrinkage and its limit). *Let $\bar u$, $\bar s$ be
cohort centres of $u_i$ and $\delta_i$, and for $\lambda\ge0$ let
$m_\lambda = m_{\mathrm a}+(A'^\top A'+\lambda I)^{-1}(A'^\top\bar u+\lambda\bar s)$,
with $s_k$ the singular values of $A'$ and $\sigma$ the smallest.*

1.  *Exactly,
    $(A'^\top A'+\lambda I)(m_\lambda-m_0) = A'^\top(\bar u-u)+\lambda(\bar s-\delta)$,
    so
    $\|m_\lambda-m_0\|\le\max_k\frac{s_k}{s_k^2+\lambda}\|\bar u-u\|+\frac{\lambda}{\sigma^2+\lambda}\|\bar s-\delta\|$.
    This holds with or without A0.*

2.  *As $\lambda\to\infty$, $m_\lambda\to m_{\mathrm a}+\bar s$. If
    $\bar s$ is the cohort mean of $\delta_i$, this limit is
    $\bar m_0+(m_{\mathrm a}-\bar m_{\mathrm a})$, the population
    mean-shift estimate.*

</div>

<div class="proof">

*Proof.* (a) $u = A'\delta$, so
$(A'^\top A'+\lambda I)\delta = A'^\top u+\lambda\delta$; subtract the
defining equation of $m_\lambda$ and bound each term in the singular
basis of $A'$. (b) $\lambda(A'^\top A'+\lambda I)^{-1}\to I$ and
$(A'^\top A'+\lambda I)^{-1}A'^\top\to0$;
$\bar s=\bar m_0-\bar m_{\mathrm a}$. ◻

</div>

<div id="thm:r2limit" class="lemma">

**Lemma 30** (What Route 2 can and cannot give). *Let units be
exchangeable draws of $(m_0,\theta')$ from a law $\mathcal L$ with
$E\|m_0\|^2<\infty$, and let the target unit’s $\theta'$ be observed.*

1.  *$m_0$ is point-identified from $\theta'$ and $\mathcal L$ if and
    only if $m_0$ is almost surely a function of $\theta'$, that is, if
    the conditional law of $m_0$ given $\theta'$ is degenerate.*

2.  *Among all functions of $\theta'$, the mean-square error is
    minimised by $E[m_0\mid\theta']$, and its advantage over the
    population mean $E m_0$ is exactly
    $$E\|m_0-Em_0\|^2-E\|m_0-E[m_0\mid\theta']\|^2 = \operatorname{tr}\operatorname{Cov}\bigl(E[m_0\mid\theta']\bigr).$$*

</div>

<div class="proof">

*Proof.* (a) If $m_0=f(\theta')$ a.s., $f$ identifies it. If the
conditional law is not degenerate on a set of positive probability, two
values of $m_0$ are compatible with the same $\theta'$ and the same
$\mathcal L$. (b) The conditional mean is the $L^2$ projection onto
functions of $\theta'$, and the law of total variance (Casella and
Berger, 2002) gives
$\operatorname{Cov}(m_0) = E\operatorname{Cov}(m_0\mid\theta')+\operatorname{Cov}(E[m_0\mid\theta'])$;
take traces. ◻

</div>

Both parts are textbook; I state them because they fix the scale for
Route 2. Part (a) is the definition of point identification written for
this problem, and it is the condition that Route 2 identifies $m_0$, of
which a common change is one sufficient case
(Theorem <a href="#thm:centred" data-reference-type="ref"
data-reference="thm:centred">28</a>(b)). Part (b) says that a cohort
method beats the population average by the variance of the reference
that the altered system explains. When pre-alteration units differ
little from one another relative to how far the alteration moves them,
that variance is small and the population average is already close to
every unit.

The next result joins Routes 1 or 3 to Route 2 without pretending the
combination is strict recovery. I call it *prior-assisted recovery*.

<div id="thm:claimB" class="proposition">

**Proposition 31** (Prior plus own data). *Let $\psi$ be a scalar
functional of $m_0$ with a cohort prior $\pi$ that is absolutely
continuous, vanishes at the ends of its support and has finite Fisher
information $J(\pi)$, and let the law of the unit’s own data depend on
$m_0$ only through $\psi$, with Fisher information $I(\psi)$.*

1.  *Every estimator satisfies
    $E_\pi E(\hat\psi-\psi)^2\ge 1/(E_\pi I(\psi)+J(\pi))$, where the
    outer expectation is over $\psi\sim\pi$. This bounds the Bayes risk
    averaged over units drawn from $\pi$, not the error for one unit.*

2.  *If $\pi=N(\mu,\tau^2)$ and the own data reduce to
    $z\mid\psi\sim N(\psi,1/I)$, the posterior mean attains the bound,
    and its root-mean-square error relative to the prior mean is
    $(1+\tau^2I)^{-1/2}$.*

</div>

<div class="proof">

*Proof.* (a) is the van Trees inequality (Van Trees, 1968; Gill and
Levit, 1995). (b) The posterior variance is $(1/\tau^2+I)^{-1}$, and
$J(\pi)=1/\tau^2$, so equality holds; divide by $\tau^2$. ◻

</div>

Part (b) is the conjugate normal model and claims nothing new; it makes
the gain of prior-assisted recovery computable before any data are
taken, from the cohort spread $\tau$ and the design’s information $I$.
Outside the Gaussian case only the bound in (a) is available in advance.
When the own data carry a nuisance of their own, $I(\psi)$ must be
replaced by the efficient information of
Theorem <a href="#thm:info" data-reference-type="ref"
data-reference="thm:info">6</a>, and the scalar form of (a) then needs
the nuisance to be known or to have its own prior; I do not state a
multivariate version. The population average is the case $I=0$, and any
$I>0$ improves on it in Bayes risk. That improvement is averaged over
units drawn from $\pi$. For a target unit that is not a draw from $\pi$,
a misspecified prior, the posterior mean can do worse than the prior
mean, so the gain rests on exchangeability as much as Route 2 itself
does.

<div id="prop:conformal" class="proposition">

**Proposition 32** (Cohort-centred channel). *Let the members be
observed on both sides of their alteration, so that each member’s
$(\Delta_i,b_i)$ is known, and let the target unit and the members be
exchangeable. Split the members into a fitting part, on which centres
$\hat D$ and $\hat b$ are computed, and a disjoint calibration part of
size $n_c\ge1/\alpha-1$. Fix scales $\varepsilon_0,\beta_0>0$ and score
every unit by
$$\varsigma_i=\max\bigl(\|\Delta_i-\hat D\|/\varepsilon_0,\ \|b_i-\hat b\|/\beta_0\bigr),$$
and let $\hat q$ be the $\lceil(1-\alpha)(n_c+1)\rceil$-th smallest
calibration score. Then the set $S_c$ of
Theorem <a href="#thm:centred" data-reference-type="ref"
data-reference="thm:centred">28</a> with centres $(\hat D,\hat b)$ and
radii $\varepsilon=\hat q\varepsilon_0$, $\beta_c=\hat q\beta_0$
contains the target’s $m_0$ with probability at least $1-\alpha$,
although the target’s own score is never computed.*

</div>

<div class="proof">

*Proof.* Conditional on the fitting part, the target’s score
$\varsigma^*$ and the calibration scores are exchangeable, so
$\Pr(\varsigma^*\le\hat q)\ge1-\alpha$ by split conformal prediction
(Vovk et al., 2005; Lei et al., 2018). The guarantee concerns
$\varsigma^*$ as a random variable and does not require it to be
observed. On the event $\varsigma^*\le\hat q$,
$\|\Delta-\hat D\|\le\varepsilon$ and $\|b-\hat b\|\le\beta_c$, and the
identity of Theorem <a href="#thm:centred" data-reference-type="ref"
data-reference="thm:centred">28</a>(a) gives
$\|A_cm_0+\tilde g-\hat b\|\le\varepsilon\|m_0\|+\beta_c$, that is
$m_0\in S_c$. ◻

</div>

If the members’ alterations are themselves estimated with error, the
calibration scores are no longer exchangeable with the target’s true
score, and the coverage holds only approximately; a valid version would
need a second conformal bound on the members’ estimation error.

# Route 3: records and preserved laws

Route 3 uses information about the unit that comes neither from its
later data nor from other units: a record of an earlier value, a stored
sample, or a relation the alteration leaves intact. These enter as
linear constraints on $m_0$.

#### Use when.

Some pre-alteration value of the unit was recorded or stored, or some
combination of its state is known to be untouched by the alteration. Its
forms:

- *Records* (Proposition <a href="#thm:count" data-reference-type="ref"
  data-reference="thm:count">33</a>): an old measurement or a stored
  sample exists; it fixes one direction per independent recorded
  coordinate, after an allowance $\epsilon$ for its noise and age.

- *Preserved laws*
  (Proposition <a href="#thm:count" data-reference-type="ref"
  data-reference="thm:count">33</a>): a combination $\ell$ with
  $\ell^\top\Delta=0$ and $\ell^\top b=0$ is known from the physics of
  the class, such as a conservation law.

- *Learned laws*
  (Proposition <a href="#prop:wedin" data-reference-type="ref"
  data-reference="prop:wedin">35</a>): no preserved combination is
  known, but a cohort can reveal one; this is Route 3 fed by Route 2.

Route 3 alone recovers $m_0$ only with $p$ independent constraints. With
fewer, use it with another route
(Theorem <a href="#thm:pairs" data-reference-type="ref"
data-reference="thm:pairs">39</a>).

A combination $\ell$ is *preserved* if $\ell^\top\Delta=0$ and
$\ell^\top b=0$. By
Proposition <a href="#prop:master" data-reference-type="ref"
data-reference="prop:master">2</a>(a) it gives the exact row
$\ell^\top A'm_0 = -\ell^\top\tilde g$. A record of coordinate $i$ gives
the row $e_i^\top m_0=v_i$. With record noise or ageing allowance, stack
all rows as $Cm_0=v+\delta$ with $\|\delta\|\le\epsilon$.

<div id="thm:count" class="proposition">

**Proposition 33** (Counting rule).

1.  *If $\mathop{\mathrm{rank}}C=p$ and $\epsilon=0$, $m_0$ is the
    unique solution.*

2.  *If $\mathop{\mathrm{rank}}C=p$, the set $\{m:\|Cm-v\|\le\epsilon\}$
    contains $m_0$ and has diameter at most
    $2\epsilon/\sigma_{\min}(C)$.*

3.  *If $\mathop{\mathrm{rank}}C=k<p$, through each point of the set
    passes an affine subspace of dimension $p-k$ that lies in it. The
    set is unbounded in the $p-k$ directions of $\ker C$, so no
    estimator has a bounded worst-case error over it without further
    information.*

</div>

<div class="proof">

*Proof.* (a) is linear algebra, and the preserved rows hold by
Proposition <a href="#prop:master" data-reference-type="ref"
data-reference="prop:master">2</a>(a). (b) For two members,
$2\epsilon\ge\|C(m-m')\|\ge\sigma_{\min}(C)\|m-m'\|$. (c) Adding a null
vector of $C$ leaves $Cm$ unchanged. ◻

</div>

Each independent record or preserved combination removes exactly one
direction of the gauge, and $p$ of them close it. In the language of
Theorem <a href="#thm:local" data-reference-type="ref"
data-reference="thm:local">5</a>, the rows of $C$ are rows that a route
adds to $D\mu$; identification needs the row space to contain the rows
of $D\bar M$, and with linear constraints on $m_0$ itself that means
rank $p$.

<div id="prop:calc" class="proposition">

**Proposition 34** (Combining constraints). *Let channels $k=1,\dots,K$
from any routes give sets $C_k$, each containing $m_0$ with probability
at least $1-\alpha_k$ when its premise holds, and let
$\mathcal C=\bigcap_kC_k$.*

1.  *Adding a channel never enlarges $\mathcal C$.*

2.  *$\Pr(m_0\in\mathcal C)\ge1-\sum_k\alpha_k$, with no independence
    between channels needed.*

3.  *An empty $\mathcal C$ shows that a premise is false or a stated
    error event occurred. A non-empty $\mathcal C$ certifies nothing.*

4.  *If $\mathcal C$ is closed and convex and $m_0\in\mathcal C$, the
    projection $\Pi_{\mathcal C}\hat x$ of any estimate $\hat x$
    satisfies
    $\|\Pi_{\mathcal C}\hat x-m_0\|^2\le\|\hat x-m_0\|^2-\|\hat x-\Pi_{\mathcal C}\hat x\|^2$.*

5.  *For independent data, the efficient information of the combined
    routes is the sum of the routes’ efficient informations when they
    share no nuisance, and at least that sum when they do.*

</div>

<div class="proof">

*Proof.* (a) Intersection. (b) Union bound on the miss events. (c)
Contrapositive of (b)’s event. (d) The projection onto a closed convex
set is firmly non-expansive, and $\Pi_{\mathcal C}m_0=m_0$. (e) Fisher
information of independent data is additive. With no shared nuisance the
Schur complements add. With a shared nuisance, the Schur complement
equals $\min_w(1,-w)^\top I(1,-w)$, a minimum of linear functions of
$I$, and is therefore superadditive; this is the concavity of the Schur
complement (Ando, 1979; Zhang, 2005). ◻

</div>

Combining sets by intersection is set-membership estimation (Schweppe,
1968; Milanese and Vicino, 1991).

A preserved combination can be learned from other units.

<div id="prop:wedin" class="proposition">

**Proposition 35** (Learned preserved law). *Assume A0 for the members
and the target. Stack the members’ alterations as
$M=[\Delta_1,\dots,\Delta_n]\in\mathbb{R}^{p\times pn}$ with
$\mathop{\mathrm{rank}}M=p-k$, $k\ge1$, and let
$L\in\mathbb{R}^{p\times k}$ be an orthonormal basis of its left null
space. Suppose the target *shares the preserved space*: the column space
of its $\Delta$ lies in that of $M$. Let $\hat M=M+E$ be the estimated
stack, $\hat\sigma_{p-k}$ its $(p-k)$-th singular value, $\hat L$ the
left singular vectors for its $k$ smallest singular values, and $\Theta$
the largest principal angle between the column spaces of $\hat L$ and
$L$. If $\hat\sigma_{p-k}>0$,*

1.  *$L^\top\Delta=0$, so the rows of $L^\top$ are preserved for the
    target and give the exact equations $L^\top(A'm_0+\tilde g)=0$;*

2.  *$\sin\Theta\le\|E\|/\hat\sigma_{p-k}$;*

3.  *$\|\hat L^\top(A'm_0+\tilde g)\|\le\sin\Theta\,\|\Delta\|\,\|m_0\|\le(\|E\|/\hat\sigma_{p-k})\,\rho\,\|m_0\|$
    when $\|\Delta\|\le\rho$.*

</div>

<div class="proof">

*Proof.* (a) Every column of $\Delta$ is a combination of columns of
$M$, which $L^\top$ annihilates; then
Proposition <a href="#prop:master" data-reference-type="ref"
data-reference="prop:master">2</a>(a) with $b=0$. (b) The left singular
subspace of $M$ for its zero singular values is the column space of $L$,
and the corresponding singular values of $\hat M$ are its $k$ smallest.
Wedin’s (1972) $\sin\Theta$ theorem bounds $\sin\Theta$ by
$\max(\|E^\top\hat L\|,\|E\hat R\|)/\delta$, with $\hat R$ the matching
right singular vectors and $\delta$ the gap between the retained
singular values of $\hat M$ and the discarded singular values of $M$,
here $\hat\sigma_{p-k}-0$; both norms are at most $\|E\|$. (c) By (a)
and A0, $A'm_0+\tilde g=\Delta m_0$ and $\Delta=(I-LL^\top)\Delta$. So
$\hat L^\top\Delta m_0=\bigl((I-LL^\top)\hat L\bigr)^\top\Delta m_0$,
and $\|(I-LL^\top)\hat L\|=\sin\Theta$. ◻

</div>

This is the point at which Routes 2 and 3 meet: the cohort supplies the
law and the unit supplies the equation. Without the shared-space
hypothesis the target’s $\Delta$ may have a component that $L^\top$ does
not annihilate, and the equations are biased by $L^\top\Delta m_0$,
exactly as in
Proposition <a href="#prop:contexts" data-reference-type="ref"
data-reference="prop:contexts">27</a>.

# How the routes work together

The routes are not alternatives. On one unit, some may be available and
some not, some may identify the reference alone and some only in
company. This section treats them as blocks of one data set and asks
four questions: when routes that each fail can succeed together, when
routes that each succeed can check one another, what each pair of routes
can do, and what is left when Route 1 is the only route there is.

#### Setting for this section.

Let $\psi\in\mathbb{R}^q$ be the target ($q=p$ for the whole reference,
$q=1$ for a functional of it) and $\nu$ every nuisance of every route,
so $\varphi=(\psi,\nu)$. Route $k$ contributes a data block
$y_k\sim N(\mu_k(\varphi),\Sigma_k)$ with $\Sigma_k$ positive definite,
the blocks are independent, and $J_k=\partial\mu_k/\partial\varphi$ has
zero columns for parameters that do not enter route $k$. Its Fisher
information is $I_k=J_k^\top\Sigma_k^{-1}J_k$. For a set $S$ of routes,
$I_S=\sum_{k\in S}I_k$. Partition any information matrix $I$ by
$(\psi,\nu)$ and define its *efficient information* for $\psi$ as the
generalised Schur complement
$$I^{\mathrm{eff}} = I_{\psi\psi}-I_{\psi\nu}I_{\nu\nu}^{+}I_{\nu\psi}.$$
I write $I_k^{\mathrm{eff}}$ and $I_S^{\mathrm{eff}}$ for the efficient
information of $I_k$ and $I_S$, and call $I_S^{\mathrm{eff}}$ the
*pooled information*. The Gaussian form is exact for linear models and
holds asymptotically for regular models by local asymptotic normality; I
state it once here and use it throughout. Route 3 records that hold
exactly enter as constraints rather than as data, and are treated in
Theorem <a href="#thm:pairs" data-reference-type="ref"
data-reference="thm:pairs">39</a>(b).

<div id="lem:pooled" class="lemma">

**Lemma 36** (Pooled identification). *Let $J=[J_\psi\ J_\nu]$ be the
stacked Jacobian of the routes in $S$ and $I=J^\top\Sigma^{-1}J$ with
$\Sigma$ block diagonal and positive definite. Then:*

1.  *for every $u\in\mathbb{R}^q$,
    $u^\top I^{\mathrm{eff}}u=\min_{w}\,(u,w)^\top I\,(u,w)$;*

2.  *$I^{\mathrm{eff}}$ is positive definite if and only if every vector
    $(u,w)\in\ker J$ has $u=0$;*

3.  *$\ker J=\bigcap_{k\in S}\ker J_k$.*

<!-- -->

1.  *If $J$ and $J_\nu$ both have constant rank on a neighbourhood of
    $\varphi^*$, then $\psi$ is locally identified at $\varphi^*$ if and
    only if $I^{\mathrm{eff}}(\varphi^*)\succ0$.*

*Without the rank condition on $J_\nu$, $I^{\mathrm{eff}}\succ0$ is
first-order identification only. For $\mu(\psi,\nu)=\psi+\nu^3$,
$J=[1,\ 3\nu^2]$ has constant rank 1 and $I^{\mathrm{eff}}=1$ at
$\nu=0$, yet $\psi=-\nu^3$ changes along the level set through the
origin. I say that $S$ *identifies* $\psi$ when
$I_S^{\mathrm{eff}}\succ0$, which means first-order identification, and
local identification at points where (d) applies. In every linear model
of this section $J$ is constant and the two coincide.*

</div>

<div class="proof">

*Proof.* Write $\tilde J=\Sigma^{-1/2}J$ and $P_\nu$ for the orthogonal
projector onto the column space of $\tilde J_\nu$, which is
$\tilde J_\nu(\tilde J_\nu^\top\tilde J_\nu)^{+}\tilde J_\nu^\top$. Then
$I^{\mathrm{eff}}=\tilde J_\psi^\top(\mathrm{Id}-P_\nu)\tilde J_\psi$.
(a) $(u,w)^\top I(u,w)=\|\tilde J_\psi u+\tilde J_\nu w\|^2$, and its
minimum over $w$ is the squared distance from $\tilde J_\psi u$ to the
column space of $\tilde J_\nu$, which is
$\|(\mathrm{Id}-P_\nu)\tilde J_\psi u\|^2=u^\top I^{\mathrm{eff}}u$. (b)
$u^\top I^{\mathrm{eff}}u=0$ if and only if $\tilde J_\psi u$ lies in
the column space of $\tilde J_\nu$, that is, if and only if
$\tilde J_\psi u+\tilde J_\nu w=0$ for some $w$. Since $\Sigma^{-1/2}$
is invertible, this says $(u,w)\in\ker J$. So a nonzero $u$ with
$u^\top I^{\mathrm{eff}}u=0$ exists exactly when $\ker J$ contains a
vector with nonzero $\psi$ part. (c) $J$ is the stack of the $J_k$, and
a vector is annihilated by a stack exactly when every block annihilates
it. (d) If $J_\nu$ has constant rank, $P_\nu$ is continuous near
$\varphi^*$ (the pseudo-inverse is continuous on matrices of fixed
rank), so $I^{\mathrm{eff}}$ is continuous and
$I^{\mathrm{eff}}(\varphi^*)\succ0$ persists on a neighbourhood. There,
by (b), no vector of $\ker J$ has a nonzero $\psi$ part, which is the
kernel condition of
Theorem <a href="#thm:local" data-reference-type="ref"
data-reference="thm:local">5</a> for the target $\psi$ at every point of
the level set near $\varphi^*$; constant rank of $J$ then gives local
identification. Conversely, if $I^{\mathrm{eff}}(\varphi^*)$ is
singular, (b) gives $(u,w)\in\ker J(\varphi^*)$ with $u\ne0$, the
condition of Theorem <a href="#thm:local" data-reference-type="ref"
data-reference="thm:local">5</a> fails at $\varphi^*$, and $\psi$ is not
locally identified. ◻

</div>

Lemma <a href="#lem:pooled" data-reference-type="ref"
data-reference="lem:pooled">36</a>(c) is the whole mechanism of
cooperation. A route leaves free the directions in its kernel. A set of
routes leaves free only the directions that every route in it leaves
free.

<div id="thm:complement" class="theorem">

**Theorem 37** (Complementary routes). *Let $S$ be a set of routes with
independent data.*

1.  **Pooling.* $S$ identifies $\psi$ if and only if no direction
    $(u,w)$ with $u\neq0$ lies in the kernel of every $J_k$, $k\in S$.*

2.  **Superadditivity.*
    $I_S^{\mathrm{eff}}\succeq\sum_{k\in S}I_k^{\mathrm{eff}}$, with
    equality when no nuisance coordinate enters two routes. This is the
    concavity of the Schur complement (Ando, 1979; Zhang, 2005).
    Consequently, if some route $k\in S$ identifies $\psi$ alone, then
    $(I_S^{\mathrm{eff}})^{-1}\preceq(I_k^{\mathrm{eff}})^{-1}$: adding
    routes never worsens the bound.*

3.  **No shared nuisance.* If no nuisance coordinate enters two routes,
    $S$ identifies $\psi$ if and only if
    $\bigcap_{k\in S}\ker I_k^{\mathrm{eff}}=\{0\}$. This needs
    $\sum_{k\in S}\mathop{\mathrm{rank}}I_k^{\mathrm{eff}}\ge q$, and it
    can hold when no single $I_k^{\mathrm{eff}}$ is positive definite.*

4.  **Shared nuisance.* If a nuisance enters two routes, $S$ can
    identify $\psi$ even when $I_k^{\mathrm{eff}}=0$ for every $k\in S$.
    Example: route 1 gives $y_1=\psi+c+e_1$ and route 2 gives
    $y_2=c+e_2$, with a common nuisance $c$ and independent
    $e_k\sim N(0,s_k^2)$. Then $I_1^{\mathrm{eff}}=I_2^{\mathrm{eff}}=0$
    and $I_S^{\mathrm{eff}}=1/(s_1^2+s_2^2)$, attained by $y_1-y_2$.*

</div>

<div class="proof">

*Proof.* (a) is Lemma <a href="#lem:pooled" data-reference-type="ref"
data-reference="lem:pooled">36</a>(b) and (c). (b) By
Lemma <a href="#lem:pooled" data-reference-type="ref"
data-reference="lem:pooled">36</a>(a),
$u^\top I_S^{\mathrm{eff}}u=\min_w\sum_k(u,w)^\top I_k(u,w)\ge\sum_k\min_w(u,w)^\top I_k(u,w)=\sum_ku^\top I_k^{\mathrm{eff}}u$,
because the minimum of a sum is at least the sum of the minima. If $w$
splits into blocks $w_k$ with $I_k$ depending on $w_k$ alone, the sum
separates and the two sides are equal. For the consequence, every
$I_j^{\mathrm{eff}}$ is positive semidefinite, so
$I_S^{\mathrm{eff}}\succeq I_k^{\mathrm{eff}}\succ0$, and matrix
inversion reverses the Loewner order on positive definite matrices. (c)
With equality in (b),
$u^\top I_S^{\mathrm{eff}}u=\sum_ku^\top I_k^{\mathrm{eff}}u$, a sum of
nonnegative terms, which vanishes exactly when
$u\in\ker I_k^{\mathrm{eff}}$ for every $k$. Each kernel has dimension
$q-\mathop{\mathrm{rank}}I_k^{\mathrm{eff}}$, and subspaces of
$\mathbb{R}^q$ whose codimensions sum to less than $q$ meet in a nonzero
vector. For the last claim take $q=2$ and two routes, one informative
only about $\psi_1$ and the other only about $\psi_2$. (d) In the order
$(\psi,c)$, $I_1=s_1^{-2}\begin{pmatrix}1&1\\1&1\end{pmatrix}$, whose
Schur complement is $s_1^{-2}-s_1^{-4}/s_1^{-2}=0$. $I_2$ has a zero
$\psi$ row, so $I_2^{\mathrm{eff}}=0$. The pooled matrix has $c$ entry
$s_1^{-2}+s_2^{-2}$ and Schur complement
$s_1^{-2}-s_1^{-4}/(s_1^{-2}+s_2^{-2})=1/(s_1^2+s_2^2)$. The estimator
$y_1-y_2=\psi+e_1-e_2$ is unbiased with that variance. ◻

</div>

Theorem <a href="#thm:complement" data-reference-type="ref"
data-reference="thm:complement">37</a>(d) is the case where routes
compensate each other. Route 1 cannot separate the reference from a
drift $c$ in its own read-out; Route 2 says nothing about the reference
but measures $c$ on other units under the same conditions. Neither
identifies anything about $\psi$, and together they identify it exactly.
The pooled information $I_S^{\mathrm{eff}}$ is the single quantity that
decides the matter, whatever the mix of routes.

<div id="thm:validate" class="theorem">

**Theorem 38** (Concurrent validation). *Let $S$ contain $K\ge2$ routes,
or disjoint groups of routes, that each identify $\psi$ alone, with
estimates $\hat\psi_k$. Stack $z=(\hat\psi_1,\dots,\hat\psi_K)$, let
$H=\mathbf1_K\otimes I_q$, and suppose that under $H_0$ (every route’s
premise holds) $z\sim N(H\psi,V)$ with $V$ known and positive definite.
When the routes share no nuisance and their data are independent, $V$ is
block diagonal with blocks $V_k$.*

1.  **Pooled estimate.* $\hat\psi=(H^\top V^{-1}H)^{-1}H^\top V^{-1}z$
    is unbiased with covariance $(H^\top V^{-1}H)^{-1}$. For block
    diagonal $V$ it is the precision-weighted mean
    $\hat\psi=(\sum_kV_k^{-1})^{-1}\sum_kV_k^{-1}\hat\psi_k$, with
    covariance $(\sum_kV_k^{-1})^{-1}\preceq V_k$ for every $k$.*

2.  **Agreement statistic.* $Q=(z-H\hat\psi)^\top V^{-1}(z-H\hat\psi)$
    has the $\chi^2_{(K-1)q}$ law under $H_0$ and is independent of
    $\hat\psi$. For block diagonal $V$,
    $Q=\sum_k(\hat\psi_k-\hat\psi)^\top V_k^{-1}(\hat\psi_k-\hat\psi)$,
    and for $K=2$,
    $Q=(\hat\psi_1-\hat\psi_2)^\top(V_1+V_2)^{-1}(\hat\psi_1-\hat\psi_2)$.*

3.  **What it detects.* If premises fail so that
    $E\hat\psi_k=\psi+\beta_k$, then $Q$ is noncentral $\chi^2_{(K-1)q}$
    with noncentrality $\lambda=\min_c(\beta-Hc)^\top V^{-1}(\beta-Hc)$,
    where $\beta=(\beta_1,\dots,\beta_K)$. For block diagonal $V$,
    $\lambda=\sum_k(\beta_k-\bar\beta)^\top V_k^{-1}(\beta_k-\bar\beta)$
    with $\bar\beta$ the precision-weighted mean of the $\beta_k$. In
    particular $\lambda=0$ if and only if all $\beta_k$ are equal, and
    then the pooled estimate carries that common bias in full.*

4.  **Agreement test and specification test.* The statistic $Q$ compares
    routes, so it needs two disjoint groups that each identify $\psi$. A
    different check needs no such groups: if the pooled model
    $y=X\varphi+\varepsilon$, $\varepsilon\sim N(0,s^2I)$, is
    overidentified, with $n$ data and $d<n$ free parameters, its scaled
    residual sum of squares is $\chi^2_{n-d}$ under the model and is a
    specification test of the pooled model as a whole
    (Theorem <a href="#thm:r1alone" data-reference-type="ref"
    data-reference="thm:r1alone">40</a>(c)). The agreement test is blind
    to a bias common to the groups, by (c); the specification test is
    blind to a fault in the column space of $X$.*

</div>

<div class="proof">

*Proof.* Whiten: $\tilde z=V^{-1/2}z=X\psi+\varepsilon$ with
$X=V^{-1/2}H$ of full column rank $q$ and $\varepsilon\sim N(0,I_{Kq})$.
(a) $\hat\psi$ is least squares on the whitened model, unbiased with
covariance $(X^\top X)^{-1}=(H^\top V^{-1}H)^{-1}$. With block diagonal
$V$, $H^\top V^{-1}H=\sum_kV_k^{-1}$ and
$H^\top V^{-1}z=\sum_kV_k^{-1}\hat\psi_k$, and
$\sum_jV_j^{-1}\succeq V_k^{-1}$ gives the order. (b)
$Q=\|(I-P_X)\tilde z\|^2=\|(I-P_X)\varepsilon\|^2$, because
$(I-P_X)X=0$. $I-P_X$ is an orthogonal projector of rank $Kq-q$, so
$Q\sim\chi^2_{(K-1)q}$. The vectors $P_X\varepsilon$ and
$(I-P_X)\varepsilon$ are jointly Gaussian and uncorrelated, hence
independent, and $\hat\psi$ is a function of the first. The block
diagonal form is the expansion of the quadratic form. For $K=2$ write
$d=\hat\psi_2-\hat\psi_1$. Then
$\hat\psi-\hat\psi_1=(V_1^{-1}+V_2^{-1})^{-1}V_2^{-1}d=V_1(V_1+V_2)^{-1}d$
and $\hat\psi-\hat\psi_2=-V_2(V_1+V_2)^{-1}d$, so
$$Q=d^\top(V_1+V_2)^{-1}\bigl(V_1V_1^{-1}V_1+V_2V_2^{-1}V_2\bigr)(V_1+V_2)^{-1}d=d^\top(V_1+V_2)^{-1}d.$$
(c) Now $\tilde z=X\psi+V^{-1/2}\beta+\varepsilon$ and
$Q=\|(I-P_X)(V^{-1/2}\beta+\varepsilon)\|^2$, which is noncentral
$\chi^2$ with
$\lambda=\|(I-P_X)V^{-1/2}\beta\|^2=\min_c\|V^{-1/2}\beta-Xc\|^2$. This
is zero exactly when $V^{-1/2}\beta=Xc$ for some $c$, that is
$\beta=Hc$, all $\beta_k$ equal to $c$. Then
$E\hat\psi=\psi+(H^\top V^{-1}H)^{-1}H^\top V^{-1}Hc=\psi+c$. The block
diagonal form of $\lambda$ follows from (a) applied to $\beta$ in place
of $z$. (d) $Q$ compares at least two estimates of $\psi$, each of which
needs a group of routes that identifies $\psi$. The residual statement
is Theorem <a href="#thm:r1alone" data-reference-type="ref"
data-reference="thm:r1alone">40</a>(c) with no fault, and its blindness
is the last sentence of that result. ◻

</div>

Parts (a) and (b) are the classical combination of estimates: the
precision-weighted mean and Cochran’s (1954) $Q$, which for $K=2$ is
Hausman’s (1978) test. With an estimated $V$ the same law holds
asymptotically, and $Q$ is a special case of Hansen’s (1982)
overidentification test. Its use here is specific. Routes that agree
have been checked against each other’s failures, not against a failure
they share. Theorem <a href="#thm:validate" data-reference-type="ref"
data-reference="thm:validate">38</a>(c) says exactly which failures
pass: those that move every route’s estimate by the same amount. A wrong
assumption common to all routes, such as a wrong model class in A1 and
A2, is one of them.

<div id="thm:pairs" class="theorem">

**Theorem 39** (Two routes). *Each pair of routes has its own
mechanism.*

1.  **Routes 1 and 2: the cohort calibrates the unit’s read-out.* Let
    route 1 give $y_1=X_1\psi+Z_1c+\varepsilon_1$ and route 2 give
    $y_2=Z_2c+\varepsilon_2$, where $c$ is a nuisance shared by the
    class (a calibration, a kernel parameter, a growth-law parameter),
    $\varepsilon_k\sim N(0,\Sigma_k)$ are independent, and
    $A_k=\Sigma_k^{-1}$. If $Z_1^\top A_1Z_1+Z_2^\top A_2Z_2$ is
    invertible,
    $$I_{12}^{\mathrm{eff}}=X_1^\top A_1X_1-X_1^\top A_1Z_1\bigl(Z_1^\top A_1Z_1+Z_2^\top A_2Z_2\bigr)^{-1}Z_1^\top A_1X_1 .$$
    The pair identifies $\psi$ if and only if $X_1u\notin Z_1(\ker Z_2)$
    for every $u\neq0$; when $Z_2$ has full column rank this reduces to
    $X_1$ having full column rank. As the smallest eigenvalue of
    $Z_2^\top A_2Z_2$ grows without bound,
    $I_{12}^{\mathrm{eff}}\to X_1^\top A_1X_1$, the information with $c$
    known.*

2.  **Routes 1 and 3: records fix some directions, later data the rest.*
    Let exact records give $C\psi=v$ with $C\in\mathbb{R}^{r\times q}$
    of rank $r<q$, let route 1 give efficient information
    $I_1^{\mathrm{eff}}$ for $\psi$, and let $N$ be an orthonormal basis
    of $\ker C$. The pair identifies $\psi$ if and only if
    $\ker C\cap\ker I_1^{\mathrm{eff}}=\{0\}$, and then any locally
    unbiased estimator that obeys the records has covariance at least
    $N(N^\top I_1^{\mathrm{eff}}N)^{-1}N^\top$, the constrained
    Cramér-Rao bound (Gorman and Hero, 1990; Stoica and Ng, 1998).*

3.  **Routes 2 and 3: records fix some directions, the cohort the rest.*
    Let $m_0\sim N(\mu,\Omega)$ over exchangeable units with
    $\Omega\succ0$, and let exact records give $Cm_0=v$ with
    $\mathop{\mathrm{rank}}C=r<p$. Then
    $$\hat m=E[m_0\mid v]=\mu+\Omega C^\top(C\Omega C^\top)^{-1}(v-C\mu),\quad \operatorname{Cov}(m_0-\hat m)=\Omega-\Omega C^\top(C\Omega C^\top)^{-1}C\Omega .$$
    The error $m_0-\hat m$ lies in $\ker C$, so the recorded directions
    are exact, and its covariance has rank $p-r$ and trace at most
    $\operatorname{tr}\Omega$. Without normality, $\hat m$ is the best
    linear predictor with the same error covariance. This is textbook
    Gaussian conditioning. It uses the cohort law only as a prior on
    $m_0$; when the target’s altered system $\theta'$ also bears on
    $m_0$, the Route 2 and 3 estimate is $E[m_0\mid\theta',v]$, whose
    mean-square error is never larger. In practice $\mu$ and $\Omega$
    are cohort estimates, and the formulas hold for their true values.*

</div>

<div class="proof">

*Proof.* (a) The joint information in the order $(\psi,c)$ is
$\begin{pmatrix}X_1^\top A_1X_1 & X_1^\top A_1Z_1\\ Z_1^\top A_1X_1 & Z_1^\top A_1Z_1+Z_2^\top A_2Z_2\end{pmatrix}$,
and the formula is its Schur complement. The stacked Jacobian is
$\begin{pmatrix}X_1&Z_1\\0&Z_2\end{pmatrix}$, whose kernel is
$\{(u,w):X_1u+Z_1w=0,\ Z_2w=0\}$. By
Lemma <a href="#lem:pooled" data-reference-type="ref"
data-reference="lem:pooled">36</a>(b) the pair identifies $\psi$ exactly
when this set contains no vector with $u\ne0$, that is, when
$X_1u=-Z_1w$ has no solution with $u\ne0$ and $w\in\ker Z_2$. If $Z_2$
has full column rank then $w=0$ and the condition is $\ker X_1=\{0\}$.
For the limit write $M=Z_1^\top A_1Z_1\succeq0$ and $T=Z_2^\top A_2Z_2$:
then $\|(M+T)^{-1}\|\le1/\lambda_{\min}(T)\to0$. (b) Every $\psi$ that
obeys the records is $\psi_0+Nz$ for a fixed solution $\psi_0$ and a
free $z\in\mathbb{R}^{q-r}$. Information transforms by the Jacobian of
the reparametrisation, so the information for $z$ is
$N^\top I_1^{\mathrm{eff}}N$. It is positive definite exactly when
$Nz\notin\ker I_1^{\mathrm{eff}}$ for every $z\ne0$, and since the range
of $N$ is $\ker C$ this is the stated condition. The Cramér-Rao bound
for $z$ is $(N^\top I_1^{\mathrm{eff}}N)^{-1}$, and $\psi$ is the linear
image $\psi_0+Nz$. (c) The formula is Gaussian conditioning on the
linear function $v=Cm_0$, whose covariance $C\Omega C^\top$ is
invertible because $\mathop{\mathrm{rank}}C=r$ and $\Omega\succ0$.
Multiplying the estimate by $C$ gives $C\hat m=v=Cm_0$, so
$C(m_0-\hat m)=0$. Writing the error covariance as
$\Omega^{1/2}(I-\Pi)\Omega^{1/2}$, with $\Pi$ the orthogonal projector
onto the column space of $\Omega^{1/2}C^\top$, which has rank $r$, gives
rank $p-r$ and the trace bound. The best linear predictor depends only
on first and second moments, which are the same. ◻

</div>

Theorem <a href="#thm:drift" data-reference-type="ref"
data-reference="thm:drift">8</a>(c)(iv) and
Theorem <a href="#thm:stamp" data-reference-type="ref"
data-reference="thm:stamp">12</a> with a sample closed before the
alteration are earlier instances of the pair 1 and 3: an old coordinate
restricts the drift to finitely many candidates, and a stored sample
measured beside a later one cancels the shared gain.
Proposition <a href="#prop:wedin" data-reference-type="ref"
data-reference="prop:wedin">35</a> is an instance of the pair 2 and 3,
in which the cohort supplies the preserved law and the unit supplies the
equation. Proposition <a href="#thm:claimB" data-reference-type="ref"
data-reference="thm:claimB">31</a> is the other mechanism of the pair 1
and 2: the cohort supplies a prior rather than a calibration, and the
result is prior-assisted rather than strict recovery.

<div id="thm:r1alone" class="theorem">

**Theorem 40** (Route 1 alone). *Suppose the target unit has no record
and no comparable units, so that every item of data is a Route 1 item
(Remark <a href="#rem:partition" data-reference-type="ref"
data-reference="rem:partition">42</a>). The rule, meaning the class
$\Gamma$ and the data maps with every known function in them, is part of
the model and not an item of data.*

1.  **When it works.* $\psi$ is identified if and only if Route 1’s own
    Jacobian, with every nuisance of its rule included, meets the
    condition of Theorem <a href="#thm:local" data-reference-type="ref"
    data-reference="thm:local">5</a>. Sufficient conditions are those of
    Theorems <a href="#thm:drift" data-reference-type="ref"
    data-reference="thm:drift">8</a> (a growth law known well enough,
    part (c)(i) or (ii)), <a href="#thm:angle" data-reference-type="ref"
    data-reference="thm:angle">9</a>
    and <a href="#thm:kernel" data-reference-type="ref"
    data-reference="thm:kernel">11</a> (independent pre- and
    post-alteration loadings with a known kernel)
    and <a href="#thm:stamp" data-reference-type="ref"
    data-reference="thm:stamp">12</a> (a designed tracer whose gain is
    shared). In each, the rule that closes the gauge is fixed in
    advance, not estimated from the unit.*

2.  **Internal checks.* An agreement test from inside needs Route 1’s
    items to split into two disjoint groups that each identify $\psi$,
    for example two memory read-outs with different kernels;
    Theorem <a href="#thm:validate" data-reference-type="ref"
    data-reference="thm:validate">38</a> then applies to the two groups,
    and a fault in the rule they share passes undetected. Without such a
    split, an overidentified rule still has a specification test, such
    as the rank test of
    Theorem <a href="#thm:drift" data-reference-type="ref"
    data-reference="thm:drift">8</a>(d) or the residual test in (c).*

3.  **What the data cannot see.* Let the working model be
    $y=X\varphi+\varepsilon$ with $X\in\mathbb{R}^{n\times d}$ of full
    column rank and $\varepsilon\sim N(0,s^2I)$, while the truth is
    $y=X\varphi+\eta\,\delta+\varepsilon$ for a misspecification
    $\delta$ of the rule. Then the least-squares estimate is biased by
    $\eta(X^\top X)^{-1}X^\top\delta$, and the scaled residual sum of
    squares is noncentral $\chi^2_{n-d}$ with noncentrality
    $\eta^2\|(I-P_X)\delta\|^2/s^2$. If $\delta$ lies in the column
    space of $X$, the true law of the data equals the working law at
    another parameter value, so no test on Route 1 data can detect the
    fault, and the bias it causes enters the estimate in full.*

</div>

<div class="proof">

*Proof.* (a) With no other items, the data are Route 1 items and
Theorem <a href="#thm:local" data-reference-type="ref"
data-reference="thm:local">5</a> applies to them alone; the cited
theorems verify its condition under their premises. (b)
Theorem <a href="#thm:validate" data-reference-type="ref"
data-reference="thm:validate">38</a>(c) and (d) with the groups in place
of routes; the specification test of
Theorem <a href="#thm:validate" data-reference-type="ref"
data-reference="thm:validate">38</a>(d) needs no split but is blind to
faults in the span, by (c). (c) The bias is
Proposition <a href="#prop:omit" data-reference-type="ref"
data-reference="prop:omit">7</a>. The residual is
$(I-P_X)y=(I-P_X)(\eta\delta+\varepsilon)$, whose squared norm over
$s^2$ is noncentral $\chi^2$ with $n-d$ degrees of freedom and the
stated noncentrality. If $\delta=Xa$, then
$X\varphi+\eta\delta=X(\varphi+\eta a)$, so the data have exactly the
working law at $\varphi+\eta a$. ◻

</div>

Theorem <a href="#thm:r1alone" data-reference-type="ref"
data-reference="thm:r1alone">40</a> is the formal version of the rare
case. When no record exists and no comparable units exist, recovery is
still possible, but only because a rule known in advance does the work
that a record or a cohort would otherwise do. The rule then carries the
whole weight: its errors in the span of the model cannot be seen and
pass straight into the reference. Any second route, even a weak one,
changes this, because a fault in the span of one route’s design is
generally outside the span of the stacked design, and then
Theorem <a href="#thm:validate" data-reference-type="ref"
data-reference="thm:validate">38</a>(c) gives it a noncentrality.

#### Use when, for each regime.

The regime is decided by which data exist, not by preference.

- *Complementary*
  (Theorem <a href="#thm:complement" data-reference-type="ref"
  data-reference="thm:complement">37</a>): every available source is
  partial. Use it when no route closes the gauge alone, for example when
  the unit’s later data leave a calibration free that other units
  measured under the same conditions can fix, or when records cover some
  coordinates and later data the others.

- *Supported*
  (Theorem <a href="#thm:complement" data-reference-type="ref"
  data-reference="thm:complement">37</a>(b)): one route recovers $m_0$
  and the others are weak. Use the weak routes to add precision, not as
  a check.

- *Concurrent validation*
  (Theorem <a href="#thm:validate" data-reference-type="ref"
  data-reference="thm:validate">38</a>): two or more independent sources
  each recover $m_0$, such as a record and a memory read-out. Use it
  whenever possible: it checks one route’s recovery against another’s. A
  specification test, available whenever the pooled model is
  overidentified, checks the model as a whole but cannot compare routes
  (Theorem <a href="#thm:validate" data-reference-type="ref"
  data-reference="thm:validate">38</a>(d)).

- *Two routes* (Theorem <a href="#thm:pairs" data-reference-type="ref"
  data-reference="thm:pairs">39</a>): exactly two kinds of source exist.
  Routes 1 and 2 when the unit has no record but can be observed later
  and a cohort shares its measurement conditions; Routes 1 and 3 when a
  partial record exists and the unit can be observed later; Routes 2 and
  3 when a partial record exists, the unit cannot be observed again, and
  a cohort exists.

- *Route 1 alone*
  (Theorem <a href="#thm:r1alone" data-reference-type="ref"
  data-reference="thm:r1alone">40</a>): no record of the unit before the
  alteration and no comparable units, as for a rare unit, but the unit
  can be observed later and the rule linking those observations to $m_0$
  is fixed in advance.

- *Not identified*: the available sources leave a direction free in all
  of them. Report a prior-assisted estimate or a set, and say which
  further source would close the gap.

<div id="tab:regimes">

| Routes that identify alone | Use when (what data exist)                                                                         | Pooled                    | What is obtained                                 | Agreement df          | Result                                                                                  |
|:---------------------------|:---------------------------------------------------------------------------------------------------|:--------------------------|:-------------------------------------------------|:----------------------|:----------------------------------------------------------------------------------------|
| none                       | every source is partial, but together they leave no direction free                                 | identifies                | strict recovery from the pool; routes compensate |                       | Thm <a href="#thm:complement" data-reference-type="ref"                                 
                                                                                                                                                                                                                                          data-reference="thm:complement">37</a>(c), (d)                                           |
| exactly one                | one source suffices, others are weak                                                               | identifies                | strict recovery; the others add precision        |                       | Thm <a href="#thm:complement" data-reference-type="ref"                                 
                                                                                                                                                                                                                                          data-reference="thm:complement">37</a>(b)                                                |
| two                        | two independent sources each suffice                                                               | identifies                | pooled estimate and one cross-check              | $q$                   | Thm <a href="#thm:validate" data-reference-type="ref"                                   
                                                                                                                                                                                                                                          data-reference="thm:validate">38</a>                                                     |
| all three                  | later data, a cohort and records each suffice                                                      | identifies                | pooled estimate and two independent cross-checks | $2q$                  | Thm <a href="#thm:validate" data-reference-type="ref"                                   
                                                                                                                                                                                                                                          data-reference="thm:validate">38</a>                                                     |
| Route 1 only available     | no pre-alteration record and no comparable units; later observations under a rule fixed in advance | identifies under its rule | strict recovery resting on the rule              | unless Route 1 splits | Thm <a href="#thm:r1alone" data-reference-type="ref"                                    
                                                                                                                                                                                                                                          data-reference="thm:r1alone">40</a>                                                      |
| none                       | some direction is free in every available source                                                   | singular                  | no strict recovery; prior-assisted or set-valued | none                  | Prop <a href="#thm:claimB" data-reference-type="ref"                                    
                                                                                                                                                                                                                                          data-reference="thm:claimB">31</a>, Prop <a href="#prop:calc" data-reference-type="ref"  
                                                                                                                                                                                                                                          data-reference="prop:calc">34</a>                                                        |

Regimes, sorted by which routes identify the target alone. “Alone” means
$I_k^{\mathrm{eff}}\succ0$; “pooled” means $I_S^{\mathrm{eff}}\succ0$
for the available set $S$. “Agreement df” are the degrees of freedom of
the cross-route statistic $Q$ of
Theorem <a href="#thm:validate" data-reference-type="ref"
data-reference="thm:validate">38</a> for a target of dimension $q$; a
group of routes that identifies the target only jointly counts as one
identifying unit. In every row, an overidentified pooled model also has
a specification test with $n-d$ degrees of freedom
(Theorem <a href="#thm:validate" data-reference-type="ref"
data-reference="thm:validate">38</a>(d)).

</div>

# The central thesis, assembled

<div id="thm:central" class="theorem">

**Theorem 41** (Reference State Recovery). *Under A1, A2 and A3, each
item restating the cited result:*

1.  **Gauge.* With the forcing offset free, the altered system
    identifies $m_0$ only up to $\mathbb{R}^p\setminus\{0\}$
    (Theorem <a href="#thm:gauge" data-reference-type="ref"
    data-reference="thm:gauge">3</a>(a)); under A0 with the dynamics
    unrestricted, only up to $\mathbb{R}^p$ minus one closed half-line
    (Theorem <a href="#thm:gauge" data-reference-type="ref"
    data-reference="thm:gauge">3</a>(b)). A size bound
    $\|\Delta\|\le\rho$, $\|b\|\le\beta$ with $\rho<\sigma_{\min}(A')$
    confines $m_0$ to a bounded set $S$; when $\rho$ is below the
    stability radius of $A'$, every nonzero point of $S$ is the
    reference of an admissible system
    (Proposition <a href="#prop:norm" data-reference-type="ref"
    data-reference="prop:norm">4</a>).*

2.  **One criterion.* Under constant rank, added information identifies
    $m_0$ locally if and only if its Jacobian kernel lies inside that of
    the reference map along the set of indistinguishable systems
    (Theorem <a href="#thm:local" data-reference-type="ref"
    data-reference="thm:local">5</a>). The attainable precision for a
    scalar functional is the inverse squared length of its loading after
    projection off the nuisance span, and is zero when the nuisance can
    imitate it (Theorem <a href="#thm:info" data-reference-type="ref"
    data-reference="thm:info">6</a>).*

3.  **Route 1.* Within the drift model D with one direction, the visits
    identify $m_0$ if and only if what is known about the growth law
    fixes the last free parameter; a known law and start suffice, and so
    does a law known up to scale and one parameter with three visits
    when the increment ratio is injective in it, while a law linear in
    time with an unknown start, or one known only to be increasing, does
    not suffice for any number of visits
    (Theorem <a href="#thm:drift" data-reference-type="ref"
    data-reference="thm:drift">8</a>). Within the memory model, $m_0$ is
    identified at every value if and only if the pre- and
    post-alteration loadings, together with any free intercept, are
    linearly independent
    (Theorems <a href="#thm:angle" data-reference-type="ref"
    data-reference="thm:angle">9</a>
    and <a href="#thm:kernel" data-reference-type="ref"
    data-reference="thm:kernel">11</a>). Precision follows the angle
    law, is best for orthogonal loadings, is bounded by the
    pre-alteration share and vanishes at the memory horizon; a flat
    post-alteration driver with a free intercept identifies $x_0$ only
    when $x_0$ equals the new level; a gain shared by two units cancels
    exactly (Theorem <a href="#thm:stamp" data-reference-type="ref"
    data-reference="thm:stamp">12</a>). Every strict recovery from
    present data reads an invariant of the unit
    (Theorem <a href="#thm:invnec" data-reference-type="ref"
    data-reference="thm:invnec">15</a>); under a known alteration with
    Hurwitz part, information that survives to long times lives only in
    conservation laws loaded by the reference
    (Theorem <a href="#thm:invhorizon" data-reference-type="ref"
    data-reference="thm:invhorizon">21</a>); an invariant escapes the
    horizon but not an unknown gain
    (Theorem <a href="#thm:invescape" data-reference-type="ref"
    data-reference="thm:invescape">22</a>).*

4.  **Route 2.* Other units identify $m_0$ pointwise if and only if
    $m_0$ is almost surely a function of $\theta'$ under the cohort law
    (Lemma <a href="#thm:r2limit" data-reference-type="ref"
    data-reference="thm:r2limit">30</a>(a)). A change common to all
    units is a sufficient condition, and the condition under which the
    cohort-centred estimate is exact; in general that estimate’s error
    is exactly the unit’s own departure from the cohort’s typical change
    (Theorem <a href="#thm:centred" data-reference-type="ref"
    data-reference="thm:centred">28</a>). The gain of the best Route 2
    estimate over the population average is the variance of $m_0$
    explained by $\theta'$
    (Lemma <a href="#thm:r2limit" data-reference-type="ref"
    data-reference="thm:r2limit">30</a>(b)), and in the Gaussian case
    adding the unit’s own information $I$ reduces the Bayes
    root-mean-square error relative to the cohort prior by the factor
    $(1+\tau^2I)^{-1/2}$
    (Proposition <a href="#thm:claimB" data-reference-type="ref"
    data-reference="thm:claimB">31</a>).*

5.  **Route 3.* Records and preserved laws identify $m_0$ if and only if
    the stacked constraints have rank $p$; with rank $k<p$, the set is
    unbounded in $p-k$ directions
    (Proposition <a href="#thm:count" data-reference-type="ref"
    data-reference="thm:count">33</a>).*

6.  **Combination.* Constraint sets from all routes intersect, never
    widen the reported set, and hold jointly with probability at least
    $1-\sum_k\alpha_k$; for independent data their efficient
    informations add, or more than add with a shared nuisance
    (Proposition <a href="#prop:calc" data-reference-type="ref"
    data-reference="prop:calc">34</a>).*

7.  **Working together.* One pooled information matrix decides
    first-order identification for every combination, and local
    identification at regular points
    (Lemma <a href="#lem:pooled" data-reference-type="ref"
    data-reference="lem:pooled">36</a>). Routes that each fail can
    identify $m_0$ together, exactly when no direction is left free by
    all of them; a shared nuisance can make two uninformative routes
    jointly exact
    (Theorem <a href="#thm:complement" data-reference-type="ref"
    data-reference="thm:complement">37</a>). Routes that each identify
    $m_0$ give a pooled estimate at least as precise as each and an
    agreement statistic with a $\chi^2_{(K-1)q}$ null law, blind only to
    a bias common to all of them; an overidentified pooled model also
    has a specification test, blind to faults in its span
    (Theorem <a href="#thm:validate" data-reference-type="ref"
    data-reference="thm:validate">38</a>). Each pair has its own
    mechanism (Theorem <a href="#thm:pairs" data-reference-type="ref"
    data-reference="thm:pairs">39</a>). When only Route 1 data exist,
    recovery rests on a rule fixed in advance, and faults of that rule
    within the span of the model can be neither detected nor removed
    (Theorem <a href="#thm:r1alone" data-reference-type="ref"
    data-reference="thm:r1alone">40</a>).*

</div>

<div class="proof">

*Proof.* Each item restates the cited results under their own
hypotheses, which the item repeats where they matter. ◻

</div>

Table <a href="#tab:routes" data-reference-type="ref"
data-reference="tab:routes">3</a> sets the three routes side by side.

<div id="tab:routes">

| Route       | Use when                                                                    | Identifies $m_0$ exactly when                                                                  | Precision set by                                                                | Typical failure                                         |
|:------------|:----------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------|:--------------------------------------------------------------------------------|:--------------------------------------------------------|
| , drift     | the unit is observed while the alteration grows along fixed directions (D)  | the known part of the growth law fixes $c$ (Thm <a href="#thm:drift" data-reference-type="ref" 
                                                                                             data-reference="thm:drift">8</a>b, c)                                                           | intercept weights $\|w\|_1$ (Thm <a href="#thm:drift" data-reference-type="ref" 
                                                                                                                                                                                              data-reference="thm:drift">8</a>e)                                               | growth law wrong; law linear in time with unknown start |
| , memory    | a slow-turnover part still carries pre-alteration exposure; known kernel    | $\mathbf1$, $\bar K$, $P$ independent                                                          | angle law; share $\bar K$                                                       | flat driver; past horizon; drifting intercept           |
| , invariant | a store the alteration cannot reach, loaded by $m_0$ in a known way         | loading injective with known nuisance (Thm <a href="#thm:invsuff" data-reference-type="ref"    
                                                                                             data-reference="thm:invsuff">14</a>)                                                            | time-independent for a conservation law                                         | unmeasured flux; unit-specific gain                     |
|             | no record; other units seen on both sides of their alteration; exchangeable | $m_0$ a function of $\theta'$ across the cohort (common change suffices)                       | idiosyncratic change; $\tau^2I$                                                 | cohort not exchangeable                                 |
|             | an old value is recorded or stored, or a preserved law is known             | $\mathop{\mathrm{rank}}C=p$                                                                    | $\sigma_{\min}(C)$, $\epsilon$                                                  | stale record; law not preserved                         |

The three routes in one frame.

</div>

#### Why three routes.

The routes sort data, not models, and the sorting is a convention. I
state it precisely so that every result has one place in it.

<div id="rem:partition" class="remark">

*Remark 42* (How information is sorted). Separate two things. The
*model* is the alteration class $\Gamma$ and the data maps with every
known function in them: a norm bound, the drift model D and its growth
law, a memory kernel, the loadings of a memory unit, a preserved
combination. An *item of data* is a measured value. Sort the items by
the unit they come from and by the last time at which the unit’s
dynamics could act on them.

- *Route 1*: an item from the target unit that depended on its state at
  some time $t\ge0$. This includes every read-out taken today of
  material still inside the unit: the altered system, a memory read-out
  (a functional of the whole path of the driver, including $u<0$), and a
  conserved store. The alteration could act on such an item, whether or
  not it did.

- *Route 2*: an item from another unit.

- *Route 3*: an item from the target unit that stopped depending on its
  state before time $0$, such as an old record or a sample closed before
  the alteration. The alteration cannot reach it by construction.

The three cases are exclusive and exhaustive by construction, so this is
a definition, not a theorem. Preserved laws are part of the model, not
items of data; they are grouped with Route 3 only because they enter as
the same linear constraints on $m_0$
(Proposition <a href="#thm:count" data-reference-type="ref"
data-reference="thm:count">33</a>). The convention settles cases that
are easy to file two ways. A memory read-out is Route 1. One old
coordinate used to anchor drift is a Route 3 record, so
Theorem <a href="#thm:drift" data-reference-type="ref"
data-reference="thm:drift">8</a>(c)(iv) is the pair of Routes 1 and 3.
Theorem <a href="#thm:stamp" data-reference-type="ref"
data-reference="thm:stamp">12</a> is Route 1 when both units are read
from present material and the pair 1 and 3 when the first is a sample
closed before the alteration. The norm bound of
Proposition <a href="#prop:norm" data-reference-type="ref"
data-reference="prop:norm">4</a> and the rule of
Theorem <a href="#thm:r1alone" data-reference-type="ref"
data-reference="thm:r1alone">40</a> belong to the model and so to no
route. I have found no item that the convention cannot place, but that
is a statement about the convention, not a proof that information has
only three sources.

</div>

# Scope

The results are exact for the linear model and local for a smooth
nonlinear one, through linearisation at each equilibrium. One nonlinear
statement is easy. Let the altered drift $f'$ satisfy
$\langle f'(x)-f'(y),x-y\rangle\le-\tilde\sigma\|x-y\|^2$, let
$m_{\mathrm a}$ be its zero, and let the class allow any pre-alteration
drift $f$ with $\|f'(m)-f(m)\|\le\rho\|m\|+\beta$ for all $m$, with
$\rho<\tilde\sigma$. Since $f(m_0)=0$,
$\|f'(m_0)\|\le\rho\|m_0\|+\beta$, and by monotonicity and
Cauchy-Schwarz
$\tilde\sigma\|m_0-m_{\mathrm a}\|^2\le\|f'(m_0)\|\,\|m_0-m_{\mathrm a}\|$;
so
$\|m_0-m_{\mathrm a}\|\le(\rho\|m_{\mathrm a}\|+\beta)/(\tilde\sigma-\rho)$,
the analogue of
Proposition <a href="#prop:norm" data-reference-type="ref"
data-reference="prop:norm">4</a>(b). A general nonlinear version of the
gauge theorem is open. The precision results assume Gaussian errors and
locally unbiased estimators. Biased estimators can do better in
mean-square error, which is exactly what
Proposition <a href="#thm:claimB" data-reference-type="ref"
data-reference="thm:claimB">31</a> exploits by adding a prior. Nothing
here says that a given system satisfies a route’s premise. That is an
empirical question for each application, and for human baselines it is
the subject of the companion paper.

# Numerical checks

Each result was checked in Python (seeds 20261217, 20261218, 20261219
and 20261220; script and output in `checks/` of the repository). A check
counts only if it computes the quantity a second way: by simulation, by
quadrature, by a construction tested against its defining property, or
by a search. A check that evaluates the formula it is meant to test is
not listed.

| Result                                                          | Check and outcome                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|:----------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Theorem <a href="#thm:gauge" data-reference-type="ref"          
 data-reference="thm:gauge">3</a>(a)                              | A Hurwitz system with reference $m$ and the observed altered system, for random $m$ in dimensions 2 to 6: built in 1,000 of 1,000 draws.                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Theorem <a href="#thm:gauge" data-reference-type="ref"          
 data-reference="thm:gauge">3</a>(b)                              | Explicit Hurwitz construction with $Am=-\tilde g$ for $m$ off the excluded half-line: 2,000 of 2,000. Necessity, by random search over $A$ with $Am=-\tilde g$: a Hurwitz $A$ found for $m=c\tilde g$ with $c>0$ in 1,354 searches and with $c<0$ in none.                                                                                                                                                                                                                                                                                                                          |
| Proposition <a href="#prop:norm" data-reference-type="ref"      
 data-reference="prop:norm">4</a>(a)–(c)                          | random systems: the reference of every admissible system lies in $S$ (400 of 400); the distance bound of (b) holds (400 of 400); for $\rho\ge\sigma$, $\beta=0$, points far along the half-line stay in $S$ (400 of 400).                                                                                                                                                                                                                                                                                                                                                           |
| Proposition <a href="#prop:norm" data-reference-type="ref"      
 data-reference="prop:norm">4</a>(d)                              | For $\rho=0.95\,r_{\mathbb C}(A')$, each sampled point of $S$ is the reference of a Hurwitz admissible system built as in the proof: 330 of 330. Non-normal example of the audit: $r_{\mathbb C}=0.050$ against $\sigma_{\min}=1.001$.                                                                                                                                                                                                                                                                                                                                              |
| Theorem <a href="#thm:local" data-reference-type="ref"          
 data-reference="thm:local">5</a>                                 | Linear case, 2,000 random $J$, $T$: the rank criterion agrees with direct variation of $T$ along $\ker J$ in 2,000 of 2,000.                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Proposition <a href="#prop:omit" data-reference-type="ref"      
 data-reference="prop:omit">7</a>                                 | Monte Carlo bias $(0.0656, 0.0063, 0.1494)$ against the formula $(0.0657, 0.0062, 0.1496)$, 200,000 replicates.                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Theorem <a href="#thm:drift" data-reference-type="ref"          
 data-reference="thm:drift">8</a>(b)                              | Every admissible start $c$ reproduces both visits: 1,469 of 1,469 (300 systems).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Theorem <a href="#thm:drift" data-reference-type="ref"          
 data-reference="thm:drift">8</a>(c)                              | \(i\) Known start, $\phi=s^{1.5}$, 500 random systems: largest relative error $6.8\times10^{-16}$. (ii) Scale and start unknown, three visits, 200 systems: one root of the ratio equation in every case, largest relative error of $\hat m_0$ $7.0\times10^{-13}$. (iii) Linear law: the increment ratio is 2.5 for start offsets 0.1, 1 and 5, so it carries no information on the start. (iv) One old coordinate, $p=3$, 300 systems: the candidate equation fits a degree-$p$ polynomial to $4.3\times10^{-15}$, at most 3 real candidates, the truth among them in 300 of 300. |
| Theorem <a href="#thm:drift" data-reference-type="ref"          
 data-reference="thm:drift">8</a>(d), (e)                         | Increments of a one-term law have rank 1. The intercept bound holds in 500 of 500 random systems with bounded deviations from a line.                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Theorem <a href="#thm:angle" data-reference-type="ref"          
 data-reference="thm:angle">9</a>(c)                              | Monte Carlo variance of the ratio estimator over the bound, 40 random designs, 20,000 replicates each: median 1.007, range 0.971 to 1.032; with $x_0<0$, 1.007. Fixed signal sizes at angles $30^\circ$, $50^\circ$, $70^\circ$, $90^\circ$ (100,000 replicates): $1.269$, $0.495$, $0.281$, $0.204$ against bounds $1.273$, $0.492$, $0.281$, $0.203$ (all $\times10^{-3}$).                                                                                                                                                                                                       |
| Theorem <a href="#thm:kernel" data-reference-type="ref"         
 data-reference="thm:kernel">11</a>(a), (b)                       | Accumulating kernel share equals $(1-t/L)^2$ to $2.2\times10^{-16}$ by quadrature; a varying path gives rank 3; a flat path, with $P$ by quadrature, gives rank 2, and along the unidentified direction $x_0$ varies by 0.12 when $x_0=5$, $x_1=7$, and by $9\times10^{-16}$ when $x_0=x_1$.                                                                                                                                                                                                                                                                                        |
| Theorem <a href="#thm:kernel" data-reference-type="ref"         
 data-reference="thm:kernel">11</a>(c)                            | Exponential kernel, share by quadrature: the bound grows by 54.60 between draws starting at $t=0$ and $t=40$, against $e^{2\lambda t}=54.60$, so the standard error grows by $e^{\lambda t}=7.39$. Monte Carlo variance lies above the bound (ratios 1,964 and 28 for draws starting at 0 and 20).                                                                                                                                                                                                                                                                                  |
| Theorem <a href="#thm:stamp" data-reference-type="ref"          
 data-reference="thm:stamp">12</a>                                | Relative variance by Monte Carlo, 400,000 replicates: $6.03\times10^{-4}$ against the first-order value $5.98\times10^{-4}$.                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Theorem <a href="#thm:invlinear" data-reference-type="ref"      
 data-reference="thm:invlinear">17</a>                            | random dimensions and invariant subspaces, three alterations each: $Lz(t)$ matches $\psi_t(Lz_0)$ to $2.3\times10^{-13}$ (relative); breaking $LB=\Lambda L$ gives median error 0.11.                                                                                                                                                                                                                                                                                                                                                                                               |
| Corollary <a href="#cor:invhurwitz" data-reference-type="ref"   
 data-reference="cor:invhurwitz">19</a>                           | Spectrum of $\Lambda$ inside that of a random Hurwitz $A'$: 500 of 500.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Theorem <a href="#thm:invhorizon" data-reference-type="ref"     
 data-reference="thm:invhorizon">21</a>                           | Zero eigenvalue of multiplicity 2: $I_{40}$ within $3.9\times10^{-10}$ of $I_\infty$; rank of $I_\infty$ equals rank of $L_0G$; loading on decaying modes only gives $I_{40}=7.0\times10^{-19}$. Hurwitz $B$ with abscissa $-0.3$: $\operatorname{tr}I_t\,e^{0.6t}$ is 9.88, 7.17, 7.07, 7.06 at $t=10,20,40,80$.                                                                                                                                                                                                                                                                   |
| Proposition <a href="#prop:leak" data-reference-type="ref"      
 data-reference="prop:leak">20</a>                                | ,000 random leaky systems: largest ratio of drift to bound 0.970.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Theorem <a href="#thm:elements" data-reference-type="ref"       
 data-reference="thm:elements">23</a>                             | Noise-free, known kink, 300 random cases: largest relative error $1.4\times10^{-13}$; unknown kink on a 239-point grid: median $2.5\times10^{-4}$. With 24 elements, lifespan 120, 1% errors, $x_0=6$, $x_1=9$: median relative error 0.016, 0.012, 0.022, 0.044, 0.163 at $T=20,40,60,80,100$ (400 replicates each).                                                                                                                                                                                                                                                               |
| Corollary <a href="#cor:closure" data-reference-type="ref"      
 data-reference="cor:closure">25</a>                              | Exact for 1,000 random gains (largest error $2.7\times10^{-15}$); variance factor 1.11 closed at $t_c$, and 2.24, 4.69, 26.2, 331 if drawn 14, 28, 56, 84 later without closure; $t_c$ assumed 1, 2, 5 too early gives relative bias $-0.9\%$, $-1.7\%$, $-4.5\%$.                                                                                                                                                                                                                                                                                                                  |
| Example <a href="#ex:mass" data-reference-type="ref"            
 data-reference="ex:mass">26</a>                                  | ,000 random rates, partitions and fluxes: largest relative error $6.2\times10^{-14}$; misspecified-$K$ and unmeasured-flux formulas hold to $6\times10^{-14}$ and $2.1\times10^{-13}$.                                                                                                                                                                                                                                                                                                                                                                                              |
| Proposition <a href="#prop:contexts" data-reference-type="ref"  
 data-reference="prop:contexts">27</a>                            | Invariant rows equal preserved rows in 500 of 500 families through the reference, and in 0 of 500 with a common offset.                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Proposition <a href="#prop:isochron" data-reference-type="ref"  
 data-reference="prop:isochron">24</a>                            | random element sets: initial ratio and age recovered to $1.1\times10^{-14}$.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Theorem <a href="#thm:centred" data-reference-type="ref"        
 data-reference="thm:centred">28</a>                              | Error identity to $1.1\times10^{-15}$ in 500 random systems; a common change recovers $m_0$ exactly in 500 of 500. Counterexample to necessity of a common change (every unit with $A=-(1+d_i)I$, so $m_0=\tilde g$ is read off the altered system): the cohort-centred error ranges from 0.003 to 12.4.                                                                                                                                                                                                                                                                            |
| Theorem <a href="#thm:shrink" data-reference-type="ref"         
 data-reference="thm:shrink">29</a>(a)                            | Identity to $2.2\times10^{-15}$ and error bound in 500 of 500 random systems.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Lemma <a href="#thm:r2limit" data-reference-type="ref"          
 data-reference="thm:r2limit">30</a>(b)                           | Gain over the cohort mean with $E[m_0\mid\theta']$ estimated by 200 nearest neighbours from 200,000 simulated units (no closed form used): 0.946 against $\operatorname{tr}\operatorname{Cov}E[m_0\mid\theta']=0.952$.                                                                                                                                                                                                                                                                                                                                                              |
| Proposition <a href="#thm:claimB" data-reference-type="ref"     
 data-reference="thm:claimB">31</a>(b)                            | RMSE ratio 0.632 simulated against 0.632 in theory ($\tau=0.1$, $I=150$, 400,000 draws).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Proposition <a href="#prop:conformal" data-reference-type="ref" 
 data-reference="prop:conformal">32</a>                           | Coverage of $S_c$ over 2,000 repetitions with heavy-tailed offsets: 0.989 against the target 0.90.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Proposition <a href="#thm:count" data-reference-type="ref"      
 data-reference="thm:count">33</a>(b)                             | Diameter bound violated in 0 of 2,000 random cases.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Proposition <a href="#prop:calc" data-reference-type="ref"      
 data-reference="prop:calc">34</a>(b), (d)                        | Two dependent channels at 90% and 95%: joint coverage 0.891 against the guarantee 0.85. Projection inequality in 2,000 of 2,000.                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Proposition <a href="#prop:wedin" data-reference-type="ref"     
 data-reference="prop:wedin">35</a>                               | $p=5$, preserved space of dimension 2, noisy cohort matrix: Wedin bound on $\sin\Theta$ holds in 500 of 500, and the tolerance bound in 500 of 500.                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Lemma <a href="#lem:pooled" data-reference-type="ref"           
 data-reference="lem:pooled">36</a>(b)                            | Kernel test and Schur test agree on 2,999 of 2,999 random, possibly rank-deficient Jacobians (one draw with a near-zero singular value, where numerical rank is ambiguous, excluded).                                                                                                                                                                                                                                                                                                                                                                                               |
| Lemma <a href="#lem:pooled" data-reference-type="ref"           
 data-reference="lem:pooled">36</a>(d)                            | Counterexample $\mu=\psi+\nu^3$: efficient information 1.0 at $\nu=0$, yet $\psi=\mp0.001$ at $\nu=\pm0.1$ gives the same $\mu$; at $\nu=0.01$ efficient information is 0 to rounding.                                                                                                                                                                                                                                                                                                                                                                                              |
| Theorem <a href="#thm:complement" data-reference-type="ref"     
 data-reference="thm:complement">37</a>(b), (d)                   | Schur complement superadditive in 5,000 of 5,000 random cases. A shared two-dimensional nuisance: smallest eigenvalue of each route’s efficient information 0 to rounding, pooled 35.7; trace of the GLS covariance 0.03625 by Monte Carlo against 0.03624 from the pooled information.                                                                                                                                                                                                                                                                                             |
| Theorem <a href="#thm:complement" data-reference-type="ref"     
 data-reference="thm:complement">37</a>(d), example               | Efficient information $0$, $0$ and $4.0$ against $1/(s_1^2+s_2^2)=4.0$; variance of $y_1-y_2$ 0.2502 against 0.25.                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Theorem <a href="#thm:validate" data-reference-type="ref"       
 data-reference="thm:validate">38</a>(a), (b)                     | $K=3$, $q=2$, 100,000 replicates: mean of $Q$ 3.993 against 4; rejection at 5% 0.0494; trace of pooled covariance 0.4487 against 0.4491; two-route identity to $8.9\times10^{-16}$.                                                                                                                                                                                                                                                                                                                                                                                                 |
| Theorem <a href="#thm:validate" data-reference-type="ref"       
 data-reference="thm:validate">38</a>(c)                          | Bias in one route: mean of $Q$ 4.273 against $4+\lambda=4.283$. Same bias in all routes: rejection 0.0494, and the pooled estimate is off by $(0.804, 0.501)$ for a bias of $(0.8, 0.5)$.                                                                                                                                                                                                                                                                                                                                                                                           |
| Theorem <a href="#thm:pairs" data-reference-type="ref"          
 data-reference="thm:pairs">39</a>(a)                             | Closed form against the Schur complement of the full information, 500 random designs: largest error $2.8\times10^{-14}$. With a rank-deficient $Z_2$, the identification condition agrees with the Schur test in 2,000 of 2,000.                                                                                                                                                                                                                                                                                                                                                    |
| Theorem <a href="#thm:pairs" data-reference-type="ref"          
 data-reference="thm:pairs">39</a>(b)                             | Constrained bound against the limit of very precise records (weight $10^{10}$), 500 designs: largest difference $5.9\times10^{-5}$.                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Theorem <a href="#thm:pairs" data-reference-type="ref"          
 data-reference="thm:pairs">39</a>(c)                             | Mean squared error 0.6322 simulated against 0.6325 in theory; error covariance of rank 2 for $p=4$, $r=2$.                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Theorem <a href="#thm:r1alone" data-reference-type="ref"        
 data-reference="thm:r1alone">40</a>(c)                           | Bias $(0.3724, 0.0679)$ simulated against $(0.3724, 0.0676)$; mean residual statistic 35.32 against 35.32; a fault in the span of the model is rejected at rate 0.0505, the nominal level.                                                                                                                                                                                                                                                                                                                                                                                          |

# Declarations

**Competing interests.** The author declares no conflict of interest and
no competing interest in relation to this work.

**Funding.** This work received no external funding. It was carried out
independently by the author.

**Use of AI.** A large language model (Assistant, Research) was used to
check derivations, to write the numerical checks and to locate
references. The author specified the research question, directed the
work and takes responsibility for the content. No AI system is listed as
an author.

# References

Almon, S. (1965). The distributed lag between capital appropriations and
expenditures. *Econometrica*, 33(1), 178–196.

Ando, T. (1979). Concavity of certain maps on positive definite matrices
and applications to Hadamard products. *Linear Algebra and its
Applications*, 26, 203–241.

Bellman, R. and Åström, K. J. (1970). On structural identifiability.
*Mathematical Biosciences*, 7(3–4), 329–339.

Calafiore, G. and El Ghaoui, L. (2004). Ellipsoidal bounds for uncertain
linear equations and dynamical systems. *Automatica*, 40(5), 773–787.

Casella, G. and Berger, R. L. (2002). *Statistical Inference*, 2nd ed.
Duxbury.

Cochran, W. G. (1954). The combination of estimates from different
experiments. *Biometrics*, 10(1), 101–129.

Efron, B. and Morris, C. (1973). Stein’s estimation rule and its
competitors: an empirical Bayes approach. *Journal of the American
Statistical Association*, 68(341), 117–130.

El Ghaoui, L. and Lebret, H. (1997). Robust solutions to least-squares
problems with uncertain data. *SIAM Journal on Matrix Analysis and
Applications*, 18(4), 1035–1064.

Faure, G. and Mensing, T. M. (2005). *Isotopes: Principles and
Applications*, 3rd ed. Wiley.

Fieller, E. C. (1954). Some problems in interval estimation. *Journal of
the Royal Statistical Society, Series B*, 16(2), 175–185.

Frisch, R. and Waugh, F. V. (1933). Partial time regressions as compared
with individual trends. *Econometrica*, 1(4), 387–401.

Gill, R. D. and Levit, B. Y. (1995). Applications of the van Trees
inequality: a Bayesian Cramér-Rao bound. *Bernoulli*, 1(1–2), 59–79.

Gorman, J. D. and Hero, A. O. (1990). Lower bounds for parametric
estimation with constraints. *IEEE Transactions on Information Theory*,
36(6), 1285–1301.

Hansen, L. P. (1982). Large sample properties of generalized method of
moments estimators. *Econometrica*, 50(4), 1029–1054.

Harris, D. C. (2015). *Quantitative Chemical Analysis*, 9th ed. W. H.
Freeman.

Hausman, J. A. (1978). Specification tests in econometrics.
*Econometrica*, 46(6), 1251–1271.

Hinrichsen, D. and Pritchard, A. J. (1986). Stability radii of linear
systems. *Systems & Control Letters*, 7(1), 1–10.

Lei, J., G’Sell, M., Rinaldo, A., Tibshirani, R. J. and Wasserman, L.
(2018). Distribution-free predictive inference for regression. *Journal
of the American Statistical Association*, 113(523), 1094–1111.

Lovell, M. C. (1963). Seasonal adjustment of economic time series and
multiple regression analysis. *Journal of the American Statistical
Association*, 58(304), 993–1010.

Manski, C. F. (2003). *Partial Identification of Probability
Distributions*. Springer.

Milanese, M. and Vicino, A. (1991). Optimal estimation theory for
dynamic systems with set membership uncertainty: an overview.
*Automatica*, 27(6), 997–1009.

Nicolaysen, L. O. (1961). Graphic interpretation of discordant age
measurements on metamorphic rocks. *Annals of the New York Academy of
Sciences*, 91, 198–206.

Oettli, W. and Prager, W. (1964). Compatibility of approximate solution
of linear equations with given error bounds for coefficients and
right-hand sides. *Numerische Mathematik*, 6, 405–409.

Raue, A., Kreutz, C., Maiwald, T., Bachmann, J., Schilling, M.,
Klingmüller, U. and Timmer, J. (2009). Structural and practical
identifiability analysis of partially observed dynamical models by
exploiting the profile likelihood. *Bioinformatics*, 25(15), 1923–1929.

Rigal, J. L. and Gaches, J. (1967). On the compatibility of a given
solution with the data of a linear system. *Journal of the ACM*, 14(3),
543–548.

Robbins, H. (1956). An empirical Bayes approach to statistics. In
*Proceedings of the Third Berkeley Symposium on Mathematical Statistics
and Probability*, Vol. 1, 157–163. University of California Press.

Rothenberg, T. J. (1971). Identification in parametric models.
*Econometrica*, 39(3), 577–591.

Schweppe, F. C. (1968). Recursive state estimation: unknown but bounded
errors and system inputs. *IEEE Transactions on Automatic Control*,
13(1), 22–28.

Stoica, P. and Marzetta, T. L. (2001). Parameter estimation problems
with singular information matrices. *IEEE Transactions on Signal
Processing*, 49(1), 87–90.

Stoica, P. and Ng, B. C. (1998). On the Cramér-Rao bound under
parametric constraints. *IEEE Signal Processing Letters*, 5(7), 177–179.

Tamer, E. (2010). Partial identification in econometrics. *Annual Review
of Economics*, 2, 167–195.

Triggs, B., McLauchlan, P. F., Hartley, R. I. and Fitzgibbon, A. W.
(2000). Bundle adjustment: a modern synthesis. In *Vision Algorithms:
Theory and Practice*, Lecture Notes in Computer Science 1883, 298–372.
Springer.

Van Trees, H. L. (1968). *Detection, Estimation, and Modulation Theory,
Part I*. Wiley.

Vovk, V., Gammerman, A. and Shafer, G. (2005). *Algorithmic Learning in
a Random World*. Springer.

Walter, E. and Pronzato, L. (1997). *Identification of Parametric Models
from Experimental Data*. Springer.

Wedin, P.-Å. (1972). Perturbation bounds in connection with singular
value decomposition. *BIT Numerical Mathematics*, 12, 99–111.

Zhang, F. (ed.) (2005). *The Schur Complement and Its Applications*.
Springer.
