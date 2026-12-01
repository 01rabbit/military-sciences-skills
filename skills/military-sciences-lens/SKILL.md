---
name: military-sciences-lens
description: Use when applying the frameworks of the Handbook of Military Sciences (Springer, 2026) as an analytical lens to CTI, threat analysis, attribution, the design of operations and countermeasures, or a review of decisions.
---

# The military sciences lens

This skill extracts questions and concepts for analysis from the chapters of the *Handbook of Military Sciences* (A. M. Sookermany, ed., Springer, 2026, CC BY 4.0) on operations and operational art, intelligence, cyber operations, irregular warfare, military history and theory, international relations, organizational rationality, logistics, and military design. The chapters read are listed under "Source."

Use it for:
- threat intelligence assessment, attribution, and estimating an attacker's intent and capability
- designing defensive operations and controls, and setting incident response policy
- reviewing an organization's decisions and plans (unclear purpose, measures that spin without effect)
- reframing wicked problems whose definition is unsettled

Do not use it for general knowledge questions or simple technical procedures. Do not use it to plan unauthorized attacks on real organizations.

## Ground rules

Applying the book's concepts to security practice is an analogy, not something the book says. In responses, separate what the book says (facts, with chapter numbers) from applications to practice (analysis, marked "by analogy" where needed).

The book itself is cautious about carrying military analogies straight into cyberspace. Chapter 6 distinguishes a "hype" camp from a data-driven, retrospective camp in cyber research and takes the latter side. Do not use dramatic metaphors such as a "cyber Pearl Harbor."

Chapter 6's references run to around 2020, and its account of US policy (such as PPD-20) reflects that time. Check separately when discussing current policy or events.

## Procedure

### 1. Identify the type of problem

First decide what type of question you are dealing with. The type changes which lenses to use and how to write the conclusion.

- Puzzle: an answer exists and can be found once the information is in (for example, where is this malware's C2?). Systematic, Jominian analysis is enough.
- Mystery: no definite answer; the situation is ambiguous and fluid (for example, what will this attacker target next, and why now?). The aim, in the Clausewitzian tradition, is to assess uncertainty and reach a deliberate judgment.
- Wicked problem: the definition of the problem itself is unsettled, and every action changes the problem through second- and third-order effects (for example, how should the whole organization's defensive posture change?). Use the design lens (L8) and the wicked-problem-design skill.

Sources: Ch. 7 (Treverton's puzzles and mysteries; Rittel and Webber's wicked problems), Ch. 48.

Do not try to solve mysteries or wicked problems like puzzles by covering every element. Chapter 7 describes how the main intelligence unit of the UN force in Mali (MINUSMA) broke down the whole of Malian society along every PMESII category and produced a 75-page collection plan that was not workable in any way. Exhaustiveness costs focus, time, and resources.

### 2. Confirm the purpose

Operations serve political ends; winning battles is not an end in itself (Ch. 3). Confirm the purpose behind the request, and check whether you can answer:

- What state of affairs should exist when this is over? (In Chapter 3, General Jim Mattis describes being able to see what policymakers did not want to happen, but not what they did want.)
- Who set this purpose, and do the stakeholders agree on it? (Ch. 7: in multinational missions, nations' undisclosed aims led to conflicting requirements.)

Unclear purposes are common. Chapter 3 accepts that there are situations where you cannot wait for a clear purpose. In that case, state that the purpose is unsettled as an assumption of the analysis, and separate the implications for each candidate purpose.

Also check whether the means have come loose from the ends. Chapter 3 argues that the concept of an operational level, meant to bring tactics and strategy closer together, tends to push them apart. In security, this corresponds to operational metrics such as detection counts or block counts becoming ends in themselves (by analogy).

### 3. Put the opponent into the analysis

Clausewitz gave reasons why war cannot be made a science or an art: moral factors, the opponent's living reaction, and the uncertainty of information (Ch. 3). He wrote that in the whole range of human activities, war most closely resembles a game of cards. You never forget your opponent when playing poker, but it is very easy to forget, when making war, that the opponent also has plans and intentions (Ch. 3).

For every measure and assessment, write down:
- how the opponent sees your actions and how they might react
- what success means to the opponent (Ch. 9 quotes Kissinger: the guerrilla wins if he does not lose; the conventional army loses if it does not win)
- whether the opponent can exploit your measures (Ch. 9: terrorism can be a strategy for provoking overreaction; Ch. 48: adversaries exploited the IDF's legal and moral constraints)

### 4. Choose lenses and apply them

Choose two to four lenses from the list below that fit the question. Applying all of them blurs the focus. Write one line on why you chose each.

### 5. Check your own analysis

Before concluding, check your analysis against the following:
- Confirmation bias: are you collecting only information that supports your hypothesis? (Ch. 7 names it as a main reason decision makers reject intelligence.)
- Solutions looking for problems: are you reading the situation as a problem that fits the capabilities or tools you want to use? (Ch. 45: fighter pilots prefer air power; Marines prefer ground combat.)
- Cherry-picking cases: are you citing only convenient past cases? (Ch. 13: the criticism of Liddell Hart's indirect approach.)
- Relying only on functional rationality: each step may be correct as a procedure, but is it sound in light of the overall purpose and effects? (Ch. 45)
- The type of error: is it a factual error (bad data) or a missing hypothesis? (Ch. 7: the distinction between intelligence error and intelligence failure.)

### 6. Output

Write in the order facts, analysis, conclusion, recommended actions. Also include:
- the type of problem (puzzle, mystery, wicked problem)
- the lenses used and their source chapters
- expressions of confidence. For mysteries, do not state conclusions as certain; give the judgment, its basis, and the indicators that would disprove it
- unsettled assumptions (purpose, the opponent's intent, and so on)

When handing over intelligence, make it timely and tied to action. When in a hurry, release it early with a clear statement that it is unprocessed and its reliability unconfirmed (Ch. 7, citing UK Ministry of Defence doctrine).

## Lenses

Each lens is split into "What the book says" and "Applying it." The application parts are analogies, not claims made by the book.

### L1 The intelligence process and its two schools (Ch. 7)

What the book says:
- Intelligence is a system that produces understanding to illuminate decision makers' options.
- The Jominian school treats the environment as a problem that can be systematically solved; the Clausewitzian school aims to assess uncertainty and reach a deliberate judgment. The criticism of the former is that it cannot take in every element, and even if it could, it would oversimplify reality.
- Direction: requirements come in three kinds: situational awareness, current operations, and future operations. In practice, the intelligence side often proposes "what you need to know" to its superiors. Unknown unknowns cannot be written as requirements.
- Collection: start with existing databases. But databases are often unstructured, incomplete, not maintained once their creator leaves, and not linked to each other.
- Processing: understand the meaning and significance of events, not just record them. Data have four Vs: volume, veracity, velocity, and variety. An intelligence error (a factual inaccuracy from poor or missing data) differs from an intelligence failure (an organizational surprise caused by wrong, missing, discarded, or inadequate hypotheses); structured analytic techniques such as ACH help reduce the latter. Social network analysis is of little use without domain knowledge.
- Dissemination: reasons consumers reject intelligence include confirmation bias, products too complex or ambiguous to act on with confidence, consumers' own sources, added uncertainty that makes policy decisions harder, consumers who are more experienced, and intelligence that is actually wrong. Over-classification causes delay; under-classification exposes sources.

Applying it:
- When defining CTI requirements, do not just wait for requests from executives; propose "what you need to know" from the intelligence side. Assume there are unknowns that cannot be written as requirements, and keep part of collection for exploration.
- When reports go unused, separate whether the cause is the recipient's existing views, the recipient's own sources, or the report's complexity, rather than only questioning its accuracy.

### L2 The nature of cyber operations (Ch. 6)

What the book says:
- Military cyber operations are defined by the actor (state military organizations), not by effect. There are three types: defense, espionage, and attack (following the US Department of Defense distinction between CND, CNE, and CNA, and JP 3-12). The chapter explains the stages with the Lockheed Martin kill chain and mentions MITRE ATT&CK as an alternative.
- Former NSA and CIA Director Michael Hayden notes that staying undetected inside a network and extracting large amounts of data is harder than breaking things; destruction is only part of the technique and tradecraft that espionage requires.
- Cyber operations are not conducted at the speed of light. Understanding a target network takes time, stages move at different speeds, some can be prepared in advance, and persistence is powerful (Buchanan).
- Attribution has three meanings (Herb Lin): identifying the machines involved, identifying the person who directly operated them, and identifying the party ultimately responsible. The third is less "who did it" than "who is responsible," and is not binary. Healey's spectrum of state responsibility has ten categories, from a state ignoring an attack to conducting it. Attribution is as much art as science, and is measured in shades rather than black and white (Rid and Buchanan).
- The risk of collateral damage is thought to be high, but targeted operations are possible, and they require correspondingly more information about the target.
- Code is reused (the NSA-developed EternalBlue exploit was used in the WannaCry attacks). Decisions must account for costs beyond the first use of an exploit (the vulnerability equities problem).
- Operations are transitory: capabilities lose their effect once discovered. The more targets they are used against, the more likely they are to be discovered, and targets differ in their ability to detect.
- Because possession of capabilities is hard to verify in advance, talk about them is "cheap talk." Reputation and credibility can still give it weight.
- As instruments of coercion, attrition, denial, and decapitation (striking command and control, leadership, key economic points, or major weapon systems) are effective, while punishment and strategies of gradual escalation are difficult (Borghard and Lonergan).
- Escalation: preparatory activity that keeps anonymity carries limited escalation risk, but the line between maintaining the status quo and escalating becomes visible only after it is crossed. The adversary has likely been inside your systems for a long time already. On the other hand, data so far show no clear pattern of escalation (Valeriano and colleagues found only two cases, both connected to Stuxnet), and one study finds a "firebreak" between cyber and conventional or nuclear responses (Kreps and Schneider). Healey argues that the persistent engagement strategy rests on assumptions about adversary behavior that may be wrong, and that the risk of miscalculation grows if many countries adopt the same strategy.
- An adversary's cyber capabilities become known only through leaks or unintended disclosure.

Applying it:
- Even when an intrusion looks like espionage, assess the impact on the assumption that the same access could be turned to destruction.
- In attribution reports, state which of the three meanings of attribution you mean, and give state involvement as a range on the ten-category spectrum. Write in degrees of confidence, not certainty.
- Treat attackers' public claims about their capabilities and vendors' exaggerated language as cheap talk, and weight them by reputation and track record.
- Include the reuse of exposed attack tools (repurposed against your organization, or by copycats) in threat estimates.

### L3 Operational art and the relationship between ends and means (Ch. 3, Ch. 10, Ch. 48)

What the book says:
- Military operations are the use of military means to reach ends that lie beyond the war itself. Tactics is about winning battles; strategy is about winning wars. When the theater is vast or the political goal blurry, a "steppingstone between tactics and strategy" is needed. The Russian general and writer Alexander Svechin usually gets the credit for putting it on paper, calling it "operational art" (Ch. 3).
- Since modern fronts make it impossible to destroy the enemy's army at a single blow, it has to be done gradually, through operations that build toward better positions for the next fight (Tukhachevsky, Ch. 3). Grant's advice to "keep moving on" captures this: a battle won or lost is "just a comma in a longer story," not a full stop (Ch. 3).
- Chapter 3 gives five reasons operations are hard: political leaders do not always pass down the "what" and the "why"; the opponent interferes ("the purpose of war is to serve policy, but the nature of war is to serve itself," Betts); the operational level becomes a domain cut off from policy; in irregular war, skillful operational art can deepen the quagmire; and while art and science can be practiced in isolation, war engages other minds.
- Chapter 3 also criticizes the concept itself: instead of pulling tactics and strategy closer together, the operational level of command tends to push them apart, and the word "art" in "operational art" may be an unfortunate misnomer.
- Each research method has limits. Operations research is one-sided and reduces things to what can be quantified. Game theory assumes rationality and cannot handle anger, revenge, or fatigue. The historical method risks drawing on irrelevant pasts. Deduction from axioms may start from axioms of little practical use (Ch. 3).
- Operational art grew out of German, Soviet, and American traditions designed for mass armies. Small militaries adopted it anyway, through a functional definition that links tactical actions to strategic objectives "regardless of scale." The risk is "tactification," applying new operational-art terminology to describe preexisting tactical actions (Ch. 10).
- Israel's Systemic Operational Design developed a language and framework to link operational art, systems thinking, and design thinking to the concrete practice of generalship and operational command (Ch. 48).

Applying it:
- Check that there is a layer linking individual defensive tactics (detection rules, patching) to the organization's purpose (business continuity, regulatory compliance). That layer is operational art: designing campaigns of actions over time, such as a sequence of hardening work or a hunt campaign, so each step leaves you better placed for the next. If measures pile up without moving toward the purpose, the layer is missing (by analogy).
- Treat an attacker's campaign the same way: read individual intrusions as commas in a longer operation and ask what position each one buys for the next.
- When adopting a new framework, check for tactification: new terms attached to the same old tasks without any change in how actions are sequenced toward objectives (by analogy).
- When modeling attackers with game theory, consider separately the situations where the rationality assumption breaks down (desire for revenge, showing off, internal circumstances).
- For the functional, small-team version of operational art and how to allocate scarce capability, use the scarce-capability-operations skill.

### L4 Irregular warfare and the gray zone (Ch. 9)

What the book says:
- Irregular warfare is a violent struggle between state and non-state actors for power, control, and legitimacy over populations. Because it is militarily asymmetric, force takes irregular forms and is combined with non-military activity. The indirect approach, winning the population and eroding the opponent's will rather than defeating the enemy, is central.
- The identification problem (Kalyvas): regular forces struggle to tell irregular fighters from civilians, and indiscriminate violence costs legitimacy and drives the population to the other side.
- The political consequences of force matter more than the act of force itself (the 2004 Madrid bombings triggered Spain's withdrawal from Iraq).
- Retaliation tends to invite new attacks and escalation (the 1986 air strikes on Libya were followed by the Lockerbie bombing; the 1998 retaliatory strikes were followed by 9/11).
- Counterterrorism sped up with F3EA (find, fix, finish, exploit, analyze), but leaning only on cheap, low-risk targeted strikes can backfire.
- The weakness of security force assistance (by-with-through and similar approaches) is misaligned interests between those who support and those supported.
- Kilcullen's "liminal warfare": irregular actors exploit the gaps between detection, attribution, and response thresholds.
- Western militaries have not institutionalized the lessons of irregular warfare, and keep cycling back to conventional warfare.

Applying it:
- Treat activity aimed at threshold gaps (hard to detect, hard to attribute, below the bar for response) as a distinct type in your threat model. Write down which threshold the activity is staying below.
- Before considering active countermeasures against an attack source, assess first the loss of legitimacy from misidentification and the chance of a chain of retaliation.
- When security operations are delegated to contractors or partners, treat misaligned interests as a major risk.

### L5 Reading motives through four views of international relations (Chs. 23–27)

When reading the motives and background of state-linked threats, do not rely on one theory. Lay the four side by side and look at the differences.

- Realism (Ch. 24): states are rational, put survival first, and seek security through self-help. The distribution of relative power matters more than absolute power. The security dilemma: one side's defensive preparations look like preparations for attack to the other, creating insecurity and a spiral of competition. It is hard to tell whether weapons or doctrine are offensive or defensive. Power measured as total resources does not convert easily into the ability to change others' behavior (Vietnam).
- Liberalism (Ch. 25): economic interdependence raises the cost of war and is one incentive to keep behavior below thresholds. Institutions and rules are sustained by reciprocity, and authoritarian states can take part. The state is a "transmission belt" for the preferences of domestic actors. Soft power is influence through attraction. Liberal states tend to turn conflicts of interest with nonliberal states into "crusades" (Doyle).
- Constructivism (Ch. 26): identity shapes interests. The UK does not fear the thousands of US nuclear weapons but worries about Iran or North Korea because of shared identity. States can act on ideas even at a material disadvantage (before the Iraq war, Saddam did not want to appear weak to enemies such as Iran). Strategic culture shapes how threats are seen and how the military is organized. Defining a conflict as "terrorism" calls up a whole set of counterterrorism policies.
- Poststructuralism (Ch. 27): threats are not objective conditions but normative, political representations. Securitization: when an issue is presented as an existential threat and the audience accepts it, measures that bypass normal politics become justified. Research questions follow a "how possible" logic rather than asking "why" In analysis, decide whose discourse, about what, where (government, politicians, media, culture), and when.

Applying it:
- In assessing the motives for a suspected state-linked attack, lay the views side by side: realism (a reaction to shifts in relative power), liberalism (action within limits that do not damage interdependence), constructivism (strategic culture and prestige), poststructuralism (how the action is narrated in the state's own discourse). Write which views explain it and which do not.
- Check whether the claim "this threat is serious" itself (inside your organization, from vendors, in the media) works as securitization, justifying budgets and measures that skip normal deliberation.

### L6 The limits of rationality and organizational pathologies (Ch. 45)

What the book says:
- Decisions are boundedly rational. Information and computing capacity are limited, people hold illusions of control and optimism bias, and laws and customs get in the way of maximizing (March, Kahneman).
- The garbage can model: choices looking for problems, solutions looking for problems, and decision makers looking for a role.
- Organizations that push division of labor and standardization become a "complex organization with simple jobs," and when each unit puts its own rules and interests first, the whole slows down.
- The irrationality of rationality: rational systems eventually produce inefficiency, unpredictability, loss of control, and dehumanization. Those with power impose rationalization on others while leaving their own work unstandardized.
- Organizational hypocrisy (Brunsson): talk and action decouple, so organizations say what they do not do and do what they cannot say. The stock justification is "there is no alternative."
- Functional rationality (a direct link between means and ends) versus substantive rationality (judged against overall consequences and values). As division of labor grows, no one asks about overall consequences. After scandals comes "forgetting work" (spreading stories, distraction, shifting blame, silencing critics, destroying evidence).
- Dynamic conservatism: attempts at change that end in staying the same.

Applying it:
- In reviews of security measures, look for gaps between stated policy and actual operation (organizational hypocrisy). Where there is a gap, separate the reason: lack of resources, or something that cannot be said.
- In post-incident reviews, evaluate separately whether each person acted correctly by procedure and what happened overall.

### L7 Handling history and past cases (Ch. 13, Ch. 3)

What the book says:
- Michael Howard's three principles: breadth (look for continuity and discontinuity over long periods), depth (study in detail from primary sources), and context (look at social, economic, and political factors).
- Clausewitz's four uses of historical examples: to explain an idea, to show an idea's application, to disprove an idea, and to derive conclusions from a complete account of events.
- Military history learned shallowly supplies arguments for any theory or opinion. Historical examples turned into principles are easily refuted. Counterinsurgency success in Malaya could not be transplanted to Kenya or Vietnam.
- Historians' caution is sometimes ignored (in 2002, before the invasion of Iraq, British leaders consciously neglected the advice of experts on Iraqi history and society).

Applying it:
- When citing past incidents or attack campaigns as evidence, say which of the four uses you are making, and write down the differences in context. Check that you are not lining up only convenient cases.

### L8 Military design: reframing wicked problems (Chs. 47–50)

What the book says:
- Planning and design differ in three ways (Ch. 49). Planning is a linear, convergent process of defining, analyzing, and detailing the problem, relying on getting the first definition right; design pursues continuous triple-loop learning, laying out multiple problem framings while attending to one's own values and assumptions. Planning participants tend to be experts inside the organization; design brings in diverse outside perspectives. Planning sees the world as knowable, predictable, and controllable; design assumes multiple perspectives, emergence, and adaptation.
- Simon described design as "problem-solving without a goal" (Ch. 49); considering candidate end states is itself part of design. Problem and solution evolve together.
- The four paradoxes of generals (Ch. 48, Israel's SOD): how to understand a reality that changes from moment to moment, how to study a future no one knows, how to understand a reality of which one is part, and how to understand the whole and the parts at once (analysis and synthesis together).
- Drift: action changes the environment, so the logic of action must be checked continuously.
- Self-disruption: consider not only the enemy's moves but the sources of resistance and friction within your own organization. To change the world, change yourself first.
- One of SOD's conditions for success is timing: start when you can influence a new emergence, rather than address a major shift. Most indicators of change in the environment can be handled with existing mindsets and capabilities (Ch. 48).
- The UK Ministry of Defence's Emergent Concepts Team (Ch. 49) treated problems as parts of complex systems, stayed aware of how it set the boundaries of a problem, and paid attention to the awkward things people tend to leave out. It worked out what sponsors needed, as opposed to what they initially sought, and identified the decisions required and who owned them. It treated design and planning as both, not either-or. Its weakness was loose anchorage in the organization and little authority to implement its recommendations.
- An evaluation at the Royal Danish Defence College (Ch. 49) found that the design gaze surfaced invisible, homeless, and transversal problems.
- Criticism of SOD (Ch. 48): its theoretical language is hard to understand and spread, and its effects are hard to verify. SOD's answer is that it complements planning and doctrine rather than replacing them.
- Design also carries connotations of deception, cunning, and manipulation, an aspect civilian designers tend to ignore that shows its closeness to military affairs (Ch. 50). Designers do not wait for complete clarity (Ch. 47).

Applying it:
- For wicked problems such as rethinking a defensive posture, do not settle the problem definition first; lay out several framings. State where you drew the boundary (what you left out of scope).
- Make finding "homeless" problems (no owner) and transversal problems (spanning units) a separate step of the review.
- Position proposals not as "a replacement for planning" but as the questioning that comes before planning. Involve people with authority to act from the start.
- For the full procedure, use the wicked-problem-design skill.

### L9 Supply chain security (Ch. 43)

What the book says:
- Logistics has to meet the extreme demands of operations while depending on a distant industrial base, and that creates tension.
- There are two approaches to managing security. A risk-based approach takes the structure of the supply chain as given and identifies risks. An adaptive-capability approach acts entrepreneurially to prepare for major crises. The need to invest in adaptive capability depends on strategic urgency (importance to operations and availability outside: the fewer substitutes and the harder it is to switch suppliers, the higher) and on the likelihood of a major crisis.
- Early in planning there is not enough information to design the best supply chain plan; it is refined step by step. Commanders cannot easily change demand or sources of supply.
- Efforts to share logistics information between nations (NATO's OLCM) stall because nations are reluctant to share information.

Applying it:
- When assessing software supply chains, estimate strategic urgency for each dependency (are there alternatives, how hard is switching), and for those with high urgency require alternatives to be prepared in addition to identifying structural risks.

### L10 Justifying knowledge (Ch. 2)

What the book says:
- Military knowledge includes propositional "knowing that" (evidence, data, formal analysis) and tacit "knowing how," built from experience and skill (case studies, after-action reviews, exercises, war games, memoirs).
- For a belief to count as knowledge it needs justification, through prior intelligence analysis, scenario planning, expert consensus, and so on.
- Falsifiability and systematic skepticism (Popper), deconstruction that reads what doctrine implies and leaves out (Derrida), and social epistemology, in which knowledge is socially and institutionally recognized (Goldman).
- "Whereas art is expressive and science is explanatory, design is expedient" (quoted from Trew and colleagues).

Applying it:
- Show the basis of assessments split into data-based grounds and experienced practitioners' intuition. Do not dismiss the latter, but list the observations that would disprove it.
- Read what the organization's "common sense" and existing runbooks assume and what they leave out.

## Related skills

This skill looks at problem type, purpose, the opponent, and organizational pathologies. Other skills in this collection go deeper on particular areas: wicked-problem-design (the full design procedure), scarce-capability-operations (operational art for small teams, command, and response cycles), and evidence-and-case-inquiry (drawing lessons from cases and checking the assumptions behind an analysis).

## Source

Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer Nature Switzerland, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0)

Chapters read in full for this skill: Ch. 2 (epistemology section), Chs. 3, 6, 7, 9, 13, 24, 25 (sections on theory and practice), 26, 27, 43 (section on supply chain security), 45, 48, and 49. For Chs. 47 and 50, only the abstracts and conclusions were consulted. For Ch. 10, the sections on the three traditions and on how small militaries applied operational art. Chapter 23 was consulted for the overview of international relations theories.
