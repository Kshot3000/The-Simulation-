## Abstract {.unnumbered}

Nobody experiences reality directly. Each of us lives inside a model that a brain builds from a thin stream of data, and physics increasingly suggests that space and time may themselves be a surface layer over something deeper. This paper joins the two observations into one framework, the *inner simulation*. It makes five claims: (1) every observer lives in a rendering, not in the source; (2) the source is real and constrains every rendering, so what survives a change of observer is our best guide to it; (3) space and time belong to the rendered layer; (4) a complete source can still be "written" partly by the choices inside it; and (5) whether something beyond the brain does the experiencing is an open question. The claims are not equally supported, and each is graded. The first has strong evidence. The second is supported and testable. The third is a serious research program without confirmation. The fourth is a philosophical position compatible with the evidence. The fifth is a conjecture that current evidence does not favor. A small computation shows a two-dimensional space being recovered from quantum entanglement alone (shape correlation 0.977), and forty distorted observers agreeing on its structure while disagreeing about its appearance. The framework is not proven here. The paper says what would refute it.

## What this paper claims, and what it does not

The word *simulation* usually refers to Nick Bostrom's argument that we may be running on some advanced civilization's computer [@1]. **That is not the claim here.** The claim is closer to home: the simulation is the one each of us is running. What you call the world is a model, built inside you, of something you never meet directly.

The idea has old roots. Kant argued that we know things only as they appear to us and never as they are in themselves [@2]. What has changed since 1781 is that parts of the idea can now be measured.

Three kinds of statement appear below, and the difference matters:

- **Established:** tested repeatedly, with little serious dispute about the result.
- **Supported or speculative:** argued for in the scientific literature, but unconfirmed or contested.
- **Proposed:** this paper's own suggestion, or a philosophical position that experiments may never settle.

No paper could prove every part of this theory with the evidence that exists today. A framework earns trust by exposing itself to failure, so Section 10 lists what would sink each claim.

## The framework

Let $S$ be the **source**: whatever exists, described only by its parts and the relations between them. Let an **observer** $o$ have a limited **access** $A_o$ to the source and a **renderer** $R_o$ that turns access into experience. Then what the observer lives in is

$$E_o = R_o\big(A_o(S)\big).$$

Two things follow at once. First, information can be lost on the way but never gained. If $I$ is mutual information, the data-processing inequality gives

$$I(S;E_o)\;\le\; I\big(S;A_o(S)\big),$$

so no experience contains more about the source than the channel let through. Second, many different sources could produce the same experience, so experience alone cannot tell us what the source *is*.

It can tell us something, though. Suppose a feature $f$ comes out the same across observers whose access and renderers are independent:

$$f(E_1)=f(E_2)=\dots=f(E_n).$$

The simplest explanation is that $f$ comes from the one thing they share, which is $S$. Call this the **agreement test**: *what survives a change of observer is our best evidence about the source.* The word *independent* carries the weight. Human beings share a visual system, so a million people agreeing about an illusion proves nothing. A telescope, a bat and a person make better witnesses.

### The five claims {.unnumbered}

| | Claim | Standing |
|:--|:-----------|:------|
| **1. Rendering** | Every observer experiences a constructed model, not the source. | Established for perception |
| **2. Constraint** | The source is real, and its relations limit every rendering. | Supported |
| **3. Interface** | Space and time belong to the rendered layer, not the source. | Speculative, actively researched |
| **4. Self-writing** | A complete source can include choices that help determine its content. | Proposed (philosophical) |
| **5. The experiencer** | What does the experiencing may not be produced by the brain. | Open; not favored by current evidence |

Claims 1 to 4 do not depend on claim 5. A reader who rejects the soul can keep the rest, and so can a reader who believes in one.

### Two layers, not one {.unnumbered}

There is an easy mistake to make here. "The brain constructs our experience of space" and "space emerges from something deeper in physics" are different statements. The first is about neurons. The second would be true of a universe with no brains in it, and the universe did well without them for billions of years. **Brains do not create spacetime.**

This paper's own proposal, the **bridge hypothesis**, is that the two are separate instances of the same *kind* of process:

$$\text{source}\;\xrightarrow{\;\text{physics}\;}\;\text{spacetime}\;\xrightarrow{\;\text{brain}\;}\;\text{experience}.$$

At both steps a richer structure is compressed into a simpler one, detail is thrown away, and relations are kept. Nothing yet confirms that this resemblance is more than an analogy.

## Evidence for claim 1: we live in a rendering

**The bottleneck.** Zheng and Meister estimate that human sensory systems gather about $10^9$ bits per second, while behavior and thought run at about 10 bits per second [@3]. On those figures, about one part in a hundred million of the incoming stream governs what we do. The rest is discarded, compressed, or handled without us.

**The hole you never see.** Each eye has a patch with no light receptors, where the optic nerve leaves. The world has no hole in it because the brain fills the gap. Figure 1 lets you catch it happening.

::: {.fig data-fig="blind" data-cap="**Figure 1. Your blind spot.** When the dot vanishes, the stripes seem to continue through the place where it was. No light from that spot is being detected. You are looking at your brain's guess."}
:::

**Same input, different worlds.** In 2015 one photograph of a dress split the internet. Lafer-Sousa and colleagues tested 1,401 people and found that they fell into distinct groups, mostly blue and black or white and gold, looking at the same image [@4]. The leading explanation is that each brain makes its own assumption about the lighting. The input was shared. The color was not.

**Perception as prediction.** In predictive-processing accounts the brain continually guesses the causes of its input and uses the senses to correct itself [@5]. Anil Seth calls the result a "controlled hallucination" [@6]. The theory is influential and still debated, but the broad point, that perception is constructed, is not in serious doubt.

**How far does it go?** Donald Hoffman and colleagues argue the strongest version: evolution rewards useful perceptions, not true ones, so experience is like a computer desktop whose icons look nothing like the circuits beneath [@7]. That goes further than the evidence allows. Berke and colleagues repeated the evolutionary simulations with creatures that had *many* goals and one fixed perceptual system. As goals multiplied, the difference between "useful" and "true" perception shrank away [@8]. This result supports claim 2 as much as it limits claim 1.

## Evidence for claim 2: the source pushes back

If experience were invention all the way down, nothing would ever surprise us. You would not stub your toe on a chair you failed to see. Physics supplies a sharper case.

**Entanglement.** Measure one particle of an entangled pair and you can predict the result for its partner, however far away it is. The natural explanation is that both carried preset answers, like a pair of gloves split between two boxes. In 1964 John Bell proved that any such account, if influences are also limited by the speed of light, can produce correlations only up to a certain strength [@9]. In the standard form of the test [@10],

$$|S_{\text{CHSH}}|\le 2 \quad\text{for preset local answers},\qquad |S_{\text{CHSH}}|\le 2\sqrt2\approx 2.83\quad\text{for quantum theory}.$$

::: {.fig data-fig="bell" data-cap="**Figure 2. Gloves against quantum theory.** Simulated pairs. The gold line is one simple preset-answer model; the blue curve is the quantum prediction. They agree at 0°, 90° and 180° and part company between. Bell's proof covers every local preset-answer model, not just this one. In this paper's simulation the best settings gave 2.00 for preset answers and 2.83 for quantum theory."}
:::

Experiments side with quantum theory. In 2015 a team at Delft closed the main loopholes together, using electron spins 1.3 km apart, and found $S = 2.42 \pm 0.20$ in 245 trials [@11]. In 2017 the Micius satellite sent entangled photons to ground stations 1,203 km apart and measured $S = 2.37 \pm 0.09$ [@12].

These results matter here in two ways. They show that our built-in picture, in which separate things have separate, settled properties, fails as a description of the source. They also show the source overruling our expectations. Einstein disliked this feature of quantum theory, and nature has it anyway. That is what constraint looks like.

Entanglement does **not** let anyone send a message faster than light. Each side alone sees random results, and the pattern shows only when the records are compared.

**A computed example.** Forty simulated observers were each given 70 of the 100 parts of a small quantum system (Section 5 describes it), a different nonlinear distortion, 20% noise, and a private orientation and scale. Their raw maps looked unrelated. After rotating, reflecting and resizing, the average shape correlation between pairs of observers was **0.990** (lowest 0.964, 780 pairs). For maps of *unrelated* sources the same procedure averaged 0.16. The observers disagreed about how the source looked and agreed about how it was arranged.

::: {.fig data-fig="observers" data-cap="**Figure 3. Six private worlds, one source.** Computed data. Before alignment each map looks like its own world. After it, the shared structure is plain. The observers were built to look at a common source, so this shows how the agreement test works. It does not show that a source exists."}
:::

This is a form of what philosophers call structural realism: science may capture the relations in nature even when it cannot say what the related things are in themselves [@13].

**The strongest pressure on claim 2.** Quantum theory may limit agreement itself. In an experiment based on the "Wigner's friend" puzzle, Proietti and colleagues used six photons to violate, by five standard deviations, an inequality that should hold if facts recorded by different observers can always be combined into one consistent account, given locality and free choice of measurements [@14]. The "observers" there were photons, not people, and critics dispute how much the result shows. If it carried over to real observers, claim 2 would have to be weakened: agreement would be a feature of large, everyday records, not a guarantee.

## Evidence for claim 3: space and time as an interface

**Time is already not what it seems.** That moving clocks run slow is established. In 1971 Hafele and Keating flew atomic clocks around the world and measured shifts of billionths of a second that agreed with relativity [@15]. Later optical clocks detected the effect of raising one clock by about a foot [@16]. Observers in relative motion can disagree about whether two distant events happened at the same time, and neither is wrong. There is no universal "now."

::: {.fig data-fig="clocks" data-cap="**Figure 4. Two clocks.** You can move into the future faster than others do. No confirmed process runs the other way. In this paper's terms, time's *rate* belongs to an observer's path. What all observers agree on is a combination of space and time called the interval."}
:::

By the agreement test, separate "space" and "time" fail and the interval passes. Hermann Minkowski drew much the same conclusion in 1908. Going further, to say that spacetime *as a whole* is not fundamental, is speculative. There are three main reasons to take it seriously.

**1. Space can be read out of entanglement.** Mark Van Raamsdonk argued that, in certain well-studied models of quantum gravity, reducing the entanglement between two regions makes the space between them stretch and pinch off [@17]. Maldacena and Susskind proposed that entanglement and wormholes are two descriptions of one thing, summarized as ER = EPR [@18]. Cao, Carroll and Michalakis showed how to recover a geometry from the entanglement in an abstract quantum state [@19].

A small version of that last idea was run for this paper. The system is a 10 × 10 set of quantum sites in its lowest-energy state. The labels were shuffled and every position removed. All that remained was the mutual information between each pair of parts, computed exactly. Treating *more entangled* as *closer* and drawing the best-fitting map gives Figure 5.

::: {.fig data-fig="emerge" data-cap="**Figure 5. Space from relations.** Computed data. The sheet matches the hidden layout with a shape correlation of 0.977. The bulge is error in the recovered map, which is close to the hidden square but not identical to it. Color marks each part's true column and was not used in the calculation."}
:::

Two dimensions carry 63% of the recovered structure, and the next largest carries 6%. A closed ring of 60 sites comes back as a circle. A control with random couplings between all parts gives no such map: its best two dimensions carry only 9% (average of 20 runs). Space appears when the entanglement has the right pattern, and otherwise it does not.

Weakening the quantum link across the middle reproduces Van Raamsdonk's picture in miniature. With the link at one tenth of its strength, the shared information between the halves falls to 1.2% of its starting value, and the closest distance across the middle grows from 1.2 to 5.7 units.

::: {.fig data-fig="tear" data-cap="**Figure 6. Pulling space apart.** Computed data. As entanglement across the middle fades, the two halves drift away from each other. Because distance is *defined* here by entanglement, the drift itself is expected. The point is that such a definition gives sensible geometry."}
:::

*What this does not show.* The state was prepared with neighbor-to-neighbor interactions, so the geometry was put in before it was read out. The computation shows that entanglement *can encode* space. It does not show that our space is made this way.

**2. Time can drop out of the equations.** In one well-known attempt to combine gravity with quantum theory, the central equation contains no time at all [@20]. Page and Wootters suggested a way out in 1983: the whole could be static while its parts, compared with one another, appear to change [@21]. In 2014 Moreva and colleagues built a toy version with two entangled photons. An observer inside the system, using one photon as a clock, sees the other evolve. An observer outside sees nothing change [@22].

::: {.fig data-fig="pw" data-cap="**Figure 7. A still world with time inside it.** A schematic of the Page and Wootters idea. On the left nothing moves. On the right, reading the clock picks out one state of the system, and time appears as the relation between the two."}
:::

The experiment illustrates the mechanism with two photons. It does not establish that time in our universe arises like this.

**3. Black holes mark where the picture fails.** In the river model, which is an exact restatement of Einstein's equations for a simple black hole, space flows inward like water, at

$$v(r) = c\,\sqrt{r_s/r},$$

where $r_s$ is the radius of the horizon [@23]. At the horizon the flow reaches light speed. At a quarter of that radius it is twice light speed. At the center the equation gives infinity, which is usually read as a sign that the theory has run out.

::: {.fig data-fig="river" data-cap="**Figure 8. The river of space.** Blue streaks are space falling inward; gold dots are light aimed outward. Outside the horizon the light escapes, at the horizon it hovers, and inside it is carried in. The river is a way of describing the geometry, not a substance."}
:::

## The black hole as a door to the future

One idea at the start of this theory was that a black hole speeds up spacetime so much that whatever goes in is carried to the end of the universe. Relativity allows a precise version of it, and the answer turns on whether you **hover** or **fall**.

Watch a distant clock from near a simple black hole that is not spinning, with its light reaching you from directly overhead. Einstein's equations give the rate at which you see it run:

$$\text{hovering: }\;\frac{1}{\sqrt{1-r_s/r}}\qquad\qquad\text{falling freely from far away: }\;\frac{1}{1+\sqrt{r_s/r}}.$$

**If you hover, the idea is right.** The first formula grows without limit near the horizon. At 1.01 times the horizon's radius the universe outside runs about 10 times fast, and at 1.0001 times it runs 100 times fast. In principle there is no ceiling: hover close enough for long enough and any amount of the future goes by. The cost is the thrust, which also grows without limit as you approach the edge.

**If you fall, the reverse happens.** The second formula never rises above 1. At the horizon the outside world appears to run at *half* speed, and it slows toward zero as you near the center. You are rushing away from the light that is chasing you. You do not see the end of the universe, and only a limited stretch of outside history ever reaches you.

::: {.fig data-fig="fall" data-cap="**Figure 9. Hover or fall.** How fast the outside universe appears to run for two observers at the same distance. Close to the horizon the hovering observer sees it race ahead and the falling one sees it slow down. Inside the horizon nothing can hover, so only the falling observer is left."}
:::

**What falling does reach is an end of time.** Inside the horizon, moving toward the center is as unavoidable as moving toward tomorrow. In Einstein's theory the center of a simple black hole is less a place than a last moment. The falling observer arrives at the end of *their own* time, not the universe's. For the black hole at the middle of our galaxy, that takes about a minute at most after crossing.

Two further facts bear on the idea:

- **Spinning black holes come closer to it.** In the idealized equations they have an inner horizon, where the entire future of the outside would arrive at once. Calculations suggest that this region is violently unstable, so the effect probably does not survive in nature [@24].
- **Black holes may outlast nearly everything.** Hawking calculated that they slowly evaporate [@37]. For one the mass of the Sun that would take around $10^{67}$ years, and for the largest around $10^{100}$. This has not been observed.

In the terms of this paper, a black hole is where two renderings of one source come apart as far as they can. One observer sees the outside world's whole future rush past, and another at the same distance sees it slow down. Neither is wrong. That is the agreement test at its most extreme, and it is why black holes are the natural place to look for whatever lies beneath time.

### The end-of-time hypothesis {.unnumbered}

This paper's proposal about black holes can now be stated: **time runs so differently in and around a black hole that anything drawn in is sent to the end of time itself, and the center is where spacetime ends.**

Three results support it.

- **By the far-away clock, the fall never finishes.** Measured in the standard time of a distant observer, an object takes *infinitely* long to reach the horizon. On that accounting, everything that has ever fallen in crosses only after all of outside time has passed.
- **The gap between clocks has no limit.** A clock held near the edge can fall behind the outside world by any amount, as Figure 9 shows. To the one holding it, the universe is on fast-forward.
- **Spacetime does end inside.** Penrose proved in 1965 that, under broad conditions, some paths inside a black hole must simply stop [@38]. In a simple black hole every path that falls in does. In Einstein's theory the center is not an object. It is an edge, with no "after" on the other side.

Two results limit it.

- **The infinite wait depends on how the clocks are compared.** The falling traveler's own watch shows a short, finite trip, and the light reaching the traveler carries only a finite stretch of outside history. So the traveler reaches *an* end of time, for everything on that path. The theory does not say they arrive at the last moment of the universe.
- **Fast time is not shown to be the cause.** In Einstein's equations the extreme clock rates and the ending both follow from the curvature of spacetime. The hypothesis goes further by making one produce the other, and nothing yet confirms that step.

In the language of claim 3, the hypothesis has a natural reading. If space and time belong to the rendering, the center of a black hole may be **where the rendering stops** and only the source remains. That is speculation. It would fail if a theory of quantum gravity showed that spacetime carries on through the center, as some "bounce" proposals suggest.

## Claim 4: the book that writes itself

If there is no universal present, some philosophers conclude that past, present and future all exist together: the **block universe** [@25]. Others hold that the future is not yet real. Relativity does not force the choice. But suppose the block view is right, and the whole story is already there. Are we only characters reading out a script?

This paper's answer is no, and the reason can be shown with something simple. Figure 10 is drawn by a fixed rule called Rule 110. Nothing in it is random, so the entire page is settled by the first row. Yet Rule 110 is capable of universal computation [@26], and for systems of that kind there is in general no shortcut to a distant row. It has to be reached by going through the rows between.

::: {.fig data-fig="rule" data-cap="**Figure 10. Settled, but not without you.** Press the button to change one cell in the first row. Everything in the second color would have been different. The page is complete, and each cell is still part of the reason it reads as it does."}
:::

Your choices stand to the block universe as those cells stand to the page. The future does not happen *in spite of* what you decide. It is what it is partly *because of* what you decide. In that sense the book writes itself, using its characters.

This view is known as compatibilism, and it is a philosophical position, not a discovery. Many philosophers accept it. Others reply that freedom requires that you could really have done otherwise, and the picture does not provide that. Nor does quantum randomness rescue the stronger kind of freedom, because a random choice is no more yours than a fixed one. In Everett's many-worlds interpretation every outcome occurs [@27], which raises the same problem in another form.

## Claim 5: who is watching?

A rendering suggests someone it is rendered *for*. This is where the theory reaches its hardest question, and where it has the least evidence.

David Chalmers separated the "easy" problems of consciousness, such as how the brain sorts signals and controls behavior, from the hard one: why any of it is *felt* [@28]. No theory has solved it. In 2025 a large collaboration tested two leading theories against each other with 256 participants. Some predictions of each held up, and key claims of both were challenged [@29].

The idea that motivated this paper is that all living things have a soul from a higher plane, and that the brain acts as something like a receiver for it. William James defended a related possibility in 1898. The dependence of mind on brain, he argued, could be the dependence of light on a prism as well as that of steam on a kettle. The brain might *transmit* consciousness instead of producing it [@30].

The case against deserves equal space:

- Injury, anesthesia, drugs and dementia change memory, character and awareness in systematic ways. The receiver view can absorb this, since a damaged radio distorts the music. But a view that can absorb any result predicts nothing.
- Nobody has detected a signal, a carrier, or any gap in the brain's physics where one would act.
- Quantum effects are sometimes proposed as the link. Tegmark calculated that quantum states in neurons would break down far too quickly to play that role [@31]. Some researchers dispute his assumptions, but the burden of proof is on the proposal.
- Living things do release energy, but the energy is accounted for by ordinary chemistry. It traces back through food and sunlight to the early universe, and no unexplained remainder has been found.

So claim 5 stays open. It is consistent with claims 1 to 4 and is not supported by them. A reader may hold it as a matter of faith or philosophy. It should not be presented as a result of science.

## Objections

**"If everything is a rendering, so is the evidence for this theory."** True, and this is why claim 2 is needed. We are never outside the rendering, but we can compare renderings, build instruments that do not share our biases, and keep what survives. That process gives no certainty. It does give better and worse maps.

**"This is just the computer-simulation hypothesis."** It is not, and it does not need it. That hypothesis faces problems of its own. Beane and colleagues worked out what a simple grid-based simulation might leave in the highest-energy cosmic rays [@32]. Vazza calculated that a universe with physics like ours could not supply the energy to simulate this one [@33]. Faizal and colleagues argue on logical grounds that no algorithm could do it [@34], a claim that rests on contested assumptions. If all of these arguments succeeded, the inner simulation would be untouched.

**"The word 'emerges' is hiding the gap."** Partly, yes. No one has derived our actual spacetime, with its matter and its expansion, from entanglement. The best-understood examples live in model universes shaped differently from ours.

**"Emergent means unreal."** It does not. A single molecule has no temperature, but a hot stove still burns. If space and time are emergent, they are real at their own level.

**"The bridge hypothesis is only an analogy."** At present, that is fair. It becomes more than an analogy only if it leads to a prediction that neither neuroscience nor physics makes alone. Section 10 suggests where one might be found.

## What would prove this wrong

| Claim | What would count against it | Where to look |
|:---|:----------|:---------|
| **1. Rendering** | Perception shown to be complete and undistorted, with no filling-in and no differences between observers given the same input. Existing data already point the other way. | Vision science |
| **2. Constraint** | Independent, well-functioning observers whose *everyday* records cannot be reconciled even in principle. | Larger "Wigner's friend" tests |
| **3. Interface** | A confirmed theory of quantum gravity in which spacetime is basic; or gravity shown to be unable to entangle two masses, which would undercut the idea that geometry is quantum at heart. | Tabletop gravity-entanglement proposals [@35; @36] |
| **Black holes** | Clocks held near a horizon shown not to slow as relativity says; or signs of a surface or barrier at the horizon that stops anything falling through; or a confirmed theory in which spacetime continues past the center. | Observations of stars and gas near black holes, gravitational waves, quantum gravity |
| **4. Self-writing** | Not directly testable. It fails if the reasoning fails, for instance if deliberation could be shown to play no causal role in action. | Philosophy, neuroscience of decision |
| **5. Experiencer** | It has no agreed test, which is its main weakness. A useful version would have to name a mental ability that persists when the brain activity known to support it is absent, under controlled conditions. | Consciousness research |
| **Bridge** | If brains and physics compress in the same way, distortions of perceived space should follow the same kind of efficiency trade-off, detail lost against structure kept, that relates entanglement to geometry. If the two follow unrelated laws, the bridge fails. | Not yet worked out; this is the next step |

The last row is the most important one for the future of this theory. Without a worked-out, numerical prediction there, the inner simulation is a way of organizing what others have found. With one, it would be a theory in the full scientific sense.

## Conclusion

We are each living in a simulation, in one specific sense: a private rendering, built from a trickle of data, of a source we do not see. The evidence for that is good. The source appears to be real, because it keeps correcting us. It may contain neither space nor time as we know them, and the evidence there is suggestive and incomplete. If the whole of it is already laid out, our choices are still part of what it says. As for whether anything beyond the brain is watching, nobody knows.

We never get to read the original. But every experiment is a comparison between translations, and what stays the same across all of them is the nearest thing we have to the text.

## Methods {.unnumbered}

The computation uses free fermions at half filling on a lattice with nearest-neighbor hopping of strength 1 and a staggered on-site mass of 1. The ground state is Gaussian, so the entropy of any one or two sites follows exactly from the correlation matrix $C_{ij}=\langle c_i^\dagger c_j\rangle$, and the mutual information is $I_{ij}=S_i+S_j-S_{ij}$. Each pair is given a length $1-\ln(I_{ij}/I_{\max})$, shortest paths through the resulting network define distance, and classical multidimensional scaling gives the coordinates. Shape correlation is $\sqrt{1-d}$, where $d$ is the Procrustes disparity. Dimension shares are fractions of the sum of positive eigenvalues. The random control uses symmetric Gaussian couplings between 100 sites. The unrelated-source comparison uses 200 pairs of independent 50-site random systems. The Bell figures come from 200,000 simulated pairs per setting. The clock rates in Section 6 are standard results for the Schwarzschild geometry, checked by tracing light rays numerically in `code/black_hole_clocks.py`. The rest can be reproduced with `code/space_from_entanglement.py`, except the unrelated-source comparison, which is in `code/null_comparison.py`.

## References {.unnumbered}

::: {#refs-list}
1. Bostrom, N. (2003). Are you living in a computer simulation? *Philosophical Quarterly*, 53, 243–255.
2. Kant, I. (1781). *Critique of Pure Reason*.
3. Zheng, J., & Meister, M. (2025). The unbearable slowness of being: Why do we live at 10 bits/s? *Neuron*, 113(2), 192–204. [doi:10.1016/j.neuron.2024.11.008](https://doi.org/10.1016/j.neuron.2024.11.008)
4. Lafer-Sousa, R., Hermann, K. L., & Conway, B. R. (2015). Striking individual differences in color perception uncovered by 'the dress' photograph. *Current Biology*, 25(13), R545–R546. [PMC4921196](https://pmc.ncbi.nlm.nih.gov/articles/PMC4921196)
5. Friston, K. (2010). The free-energy principle: a unified brain theory? *Nature Reviews Neuroscience*, 11, 127–138.
6. Seth, A. (2021). *Being You: A New Science of Consciousness*. Faber & Faber.
7. Hoffman, D. D., Singh, M., & Prakash, C. (2015). The interface theory of perception. *Psychonomic Bulletin & Review*, 22, 1480–1506.
8. Berke, M. D., Walter-Terrill, R., Jara-Ettinger, J., & Scholl, B. J. (2022). Flexible goals require that inflexible perceptual systems produce veridical representations. *Cognitive Science*, 46(10), e13195. [doi:10.1111/cogs.13195](https://doi.org/10.1111/cogs.13195)
9. Bell, J. S. (1964). On the Einstein Podolsky Rosen paradox. *Physics*, 1, 195–200.
10. Clauser, J. F., Horne, M. A., Shimony, A., & Holt, R. A. (1969). Proposed experiment to test local hidden-variable theories. *Physical Review Letters*, 23, 880–884.
11. Hensen, B., et al. (2015). Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres. *Nature*, 526, 682–686. [doi:10.1038/nature15759](https://doi.org/10.1038/nature15759)
12. Yin, J., et al. (2017). Satellite-based entanglement distribution over 1200 kilometers. *Science*, 356, 1140–1144. [arXiv:1707.01339](https://arxiv.org/abs/1707.01339)
13. Worrall, J. (1989). Structural realism: The best of both worlds? *Dialectica*, 43, 99–124.
14. Proietti, M., et al. (2019). Experimental test of local observer independence. *Science Advances*, 5(9), eaaw9832. [doi:10.1126/sciadv.aaw9832](https://doi.org/10.1126/sciadv.aaw9832)
15. Hafele, J. C., & Keating, R. E. (1972). Around-the-world atomic clocks: Observed relativistic time gains. *Science*, 177, 168–170.
16. Chou, C. W., Hume, D. B., Rosenband, T., & Wineland, D. J. (2010). Optical clocks and relativity. *Science*, 329, 1630–1633.
17. Van Raamsdonk, M. (2010). Building up spacetime with quantum entanglement. *General Relativity and Gravitation*, 42, 2323–2329. [arXiv:1005.3035](https://arxiv.org/abs/1005.3035)
18. Maldacena, J., & Susskind, L. (2013). Cool horizons for entangled black holes. *Fortschritte der Physik*, 61, 781–811. [arXiv:1306.0533](https://arxiv.org/abs/1306.0533)
19. Cao, C., Carroll, S. M., & Michalakis, S. (2017). Space from Hilbert space: Recovering geometry from bulk entanglement. *Physical Review D*, 95, 024031. [arXiv:1606.08444](https://arxiv.org/abs/1606.08444)
20. DeWitt, B. S. (1967). Quantum theory of gravity. I. The canonical theory. *Physical Review*, 160, 1113–1148.
21. Page, D. N., & Wootters, W. K. (1983). Evolution without evolution: Dynamics described by stationary observables. *Physical Review D*, 27, 2885–2892.
22. Moreva, E., et al. (2014). Time from quantum entanglement: An experimental illustration. *Physical Review A*, 89, 052122. [arXiv:1310.4691](https://arxiv.org/abs/1310.4691)
23. Hamilton, A. J. S., & Lisle, J. P. (2008). The river model of black holes. *American Journal of Physics*, 76, 519–532. [arXiv:gr-qc/0411060](https://arxiv.org/abs/gr-qc/0411060)
24. Poisson, E., & Israel, W. (1990). Internal structure of black holes. *Physical Review D*, 41, 1796–1809.
25. Putnam, H. (1967). Time and physical geometry. *Journal of Philosophy*, 64, 240–247.
26. Cook, M. (2004). Universality in elementary cellular automata. *Complex Systems*, 15, 1–40.
27. Everett, H. (1957). "Relative state" formulation of quantum mechanics. *Reviews of Modern Physics*, 29, 454–462.
28. Chalmers, D. J. (1995). Facing up to the problem of consciousness. *Journal of Consciousness Studies*, 2(3), 200–219.
29. Cogitate Consortium, et al. (2025). Adversarial testing of global neuronal workspace and integrated information theories of consciousness. *Nature*, 642, 133–142. [doi:10.1038/s41586-025-08888-1](https://doi.org/10.1038/s41586-025-08888-1)
30. James, W. (1898). *Human Immortality: Two Supposed Objections to the Doctrine*. Houghton Mifflin. [Full text](https://en.wikisource.org/wiki/Human_Immortality:_Two_Supposed_Objections_to_the_Doctrine)
31. Tegmark, M. (2000). Importance of quantum decoherence in brain processes. *Physical Review E*, 61, 4194–4206. [arXiv:quant-ph/9907009](https://arxiv.org/abs/quant-ph/9907009)
32. Beane, S. R., Davoudi, Z., & Savage, M. J. (2014). Constraints on the universe as a numerical simulation. *European Physical Journal A*, 50, 148. [arXiv:1210.1847](https://arxiv.org/abs/1210.1847)
33. Vazza, F. (2025). Astrophysical constraints on the simulation hypothesis for this Universe. *Frontiers in Physics*, 13, 1561873. [doi:10.3389/fphy.2025.1561873](https://doi.org/10.3389/fphy.2025.1561873)
34. Faizal, M., Krauss, L. M., Shabir, A., & Marino, F. (2025). Consequences of undecidability in physics on the theory of everything. [arXiv:2507.22950](https://arxiv.org/abs/2507.22950)
35. Bose, S., et al. (2017). Spin entanglement witness for quantum gravity. *Physical Review Letters*, 119, 240401.
36. Marletto, C., & Vedral, V. (2017). Gravitationally induced entanglement between two massive particles is sufficient evidence of quantum effects in gravity. *Physical Review Letters*, 119, 240402.
37. Hawking, S. W. (1975). Particle creation by black holes. *Communications in Mathematical Physics*, 43, 199–220.
38. Penrose, R. (1965). Gravitational collapse and space-time singularities. *Physical Review Letters*, 14, 57–59.
:::
