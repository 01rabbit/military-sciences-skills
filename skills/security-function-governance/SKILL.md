---
name: security-function-governance
description: Use when designing or reviewing how executives and oversight bodies control, and take advice from, powerful security functions such as privileged administrators, red teams, SOCs, and internal investigators, based on research on civilian control of the military and civil-military relations.
---

# Governing powerful security functions

This skill draws on Chapters 15 (the intersection of military and society), 16 (civil-military relations), 22 (military and civilian forces in domestic security), and 33 (military sociology) of the *Handbook of Military Sciences* (A. M. Sookermany, ed., Springer, 2026, CC BY 4.0), read in full, plus part of Chapter 41 (economics, logistics, and human resources). It turns them into a procedure for designing control and advice.

Every application of civilian control of the military to the governance of security organizations is an analogy, and responses must say so.

## The core problem

Armed forces exist to protect society from outside threats, but militaries often overstep this role and become political actors, undermining the system they are meant to protect. The challenge is to build armed forces capable of protecting the state that refrain from using their power to decide its political affairs (Ch. 16). Huntington focused on the paradox that a military strong enough to protect the people could also use that power against the polity (Ch. 15).

Application (by analogy): domain administrators, EDR and SIEM administrators, red teams, and insider-threat investigators hold authority that can protect the organization and authority that can harm it, at the same time. The purpose of control is not to weaken that power but to keep the protective capability while preventing misuse.

Intrusion is not limited to outright takeover. Armed forces can also undermine civilian authority in subtler ways: defying orders, challenging decisions, and using formal and informal channels to exert undue influence over policymakers (Ch. 16).

## When to use it

- Designing the authority, oversight, and reporting lines of teams with privileged access
- Reviewing the relationship between the CISO or security function and executives or the board
- Checking whether the security function's work is spreading beyond its proper scope
- Building a way for the security side's assessment to reach executives accurately before major decisions

## 1. Choose a form of control

Huntington's "objective control": civilians are responsible for political and policy objectives, and the armed forces have near-complete discretion in implementation. Control is maintained by cultivating a strong professional ethic inside the military (Ch. 15).

Janowitz's alternative: the military should understand not only the management of violence but also the political and economic implications of using force, and should be representative of society. Allowing the military a monopoly on military competence, as Huntington suggests, would not minimize its power but increase it. To maximize civilian control, the military must be civilianized, not militarized (Ch. 33).

Feaver's principal-agent theory: when the preferences of civilians (principals) and the military (agent) align, the military complies. When they diverge, there is an incentive to shirk. Civilians reduce shirking with monitoring backed by sanctions (Ch. 15, Ch. 16). This is a more intrusive form of control that goes past Huntington's wall (Ch. 16).

Choosing by resources and opportunities (Ch. 16):
- With ample resources and opportunities, strong control through monitoring and sanctions
- With few, weaker forms: legitimization strategies that change military norms, or compensation strategies that buy compliance with rewards
- Trinkunas identifies four strategies: appeasement, monitoring, divide and conquer, and sanctioning. The choice is conditioned, but not determined, by the breadth of the opportunities civilians have; whether they use them depends on the actors

Application (by analogy): for teams with large authority, start from objective control, with executives setting purpose and scope and the team choosing the means, while writing down how work logs are monitored and how deviations are sanctioned. At the same time, make sure the team understands business impact, and make its makeup diverse.

## 2. Answer "who guards the guardians?" with organization

The defense ministry is the linchpin of civilian control, "widely viewed as the best solution to the classic paradox, 'Who guards the guardians?'" It prepares the armed forces to serve the government's policy goals and acts as a buffer between the president and the service branches. If active or retired officers occupy too many top positions in the defense sector, loyalties split, undue influence grows, and other perspectives are shut out. Enough civilians are needed (Ch. 16).

Institutional design changes the channels of influence (Ch. 16):
- When authority is divided, the military can play civilian power centers against each other. In the United States, control split between federal and state levels and between the executive and Congress created this room
- Avant argued that unified political institutions in Britain let civilians intervene to shape doctrine and adapt to changing threats, while divided institutions in the United States left autonomy to rigid military planners
- The more concentrated decision authority is, and the more insulated decision makers are from pressure, the fewer divisions the military can exploit

Application (by analogy): do not staff the role that oversees the security function only with people from security. When oversight is split across several departments, a strong function can play the overseers against each other. Make oversight a single point of contact, and put someone who understands the technology there.

## 3. The overseers' lack of expertise is the biggest weakness

In transitional states, civilians' lack of defense knowledge creates dependence on the military and strengthens the military's sense of itself as guardian of the national interest. Even established democracies struggle with a shortage of civilian expertise (Ch. 16).

In a 2014 US survey, half of nonveteran civilians said military rather than political goals should determine the use of force, and 83% said a civilian government should let the military take over running a war (Ch. 16). When society admires the military without understanding it, politicians defer to generals, and senior officers face perverse incentives to use the threat of public opposition or resignation to extract policy concessions (Ch. 16).

Application (by analogy): when "leave security to the experts" goes too far, the security function's judgment becomes the business decision. Put people on the executive side who can judge the technology, or set up a way to get an outside second opinion.

## 4. Design the assessment that comes before major decisions

Risa Brooks studied how strategic assessment fails before states decide to go to war. Overestimating one's own military capability, or a mismatch between military capability and political goals, leads to inept deliberation and unnecessary war (Ch. 15). She identified four components of strategic assessment (Ch. 15):

1. Information sharing: whether or not their views are accepted, military leaders can share their point of view candidly
2. Strategic coordination: institutions for evaluating alternatives, developing operational plans, and aligning policy goals with military action, with candid exchange of assumptions and risks
3. Authorization: managing the immediate problems of turning strategy into action
4. Structural competence: the military's capacity for self-examination, for example promotion based on merit rather than politics

Brooks concluded that strategic assessment works best when civil-military agreement is high and civilians control the balance of authority (Ch. 15).

Application (by analogy): before a large investment or a decision on breach response policy, create a place where the security function can candidly present assessments that run against what executives want to hear. Lay out alternatives, assumptions, and risks in writing. Check whether evaluation and promotion inside the function rest on professional soundness rather than pleasing executives.

There is also a debate about resignation. One side holds that resignation is a rare but important expression of moral agency; the other holds that commanders who resign improperly insert themselves into the policy arena and undermine civilian control (Ch. 15). Whether a security leader should use the threat of resignation to push a policy through overlaps with this debate (by analogy).

## 5. Watch for mission creep

Chapter 22 offers three explanations for the military's growing role in domestic security:
- Changes in the international threat and risk environment: transnational threats overwhelm police and civilian capabilities and call for the military's special capabilities and ready personnel
- Domestic political, economic, and institutional interests: actors who gain from framing problems as security threats that call for a militarized response
- Institutional imitation: in situations of high complexity and no agreed-upon measures of success, organizations mimic other organizations that look successful and legitimate. This happens as improvised adaptation, not as a deliberate plan

Chapter 41 also notes how threat perceptions are constructed. In the US worldview, the planet is full of potential enemies and foes, and the defense budget is correspondingly enormous. The military ends up doing almost everything, from disaster relief to lethal drone operations and digital warfare, often outside the general public's view (Ch. 41).

Dangers as the scope expands (Ch. 22):
- Cultural difference: the core premise of police is to apply minimum force; the military, at its core, is about winning wars by applying maximum force
- On May 20, 1997, US Marines on an anti-drug patrol along the US-Mexican border accidentally shot and killed an American high school student
- On November 13, 2015, during the attack on the Bataclan concert hall in Paris, soldiers refused police requests to help move into the hall, saying they were not authorized to do so. It took another 30 minutes for special police units to arrive. A clear legal framework, rules of engagement, and training are needed, along with the ability to work flexibly and closely with police in exceptional situations
- Visible protective security can be politically difficult to scale down, with no clear exit option, and deploying soldiers risks diverting investment from civilian capabilities and agencies

Application (by analogy):
- When the security function widens the scope of monitoring or investigation, distinguish whether it is driven by changes in the external environment, by the function's need to show its relevance, or by copying other companies
- Bringing security methods into areas that HR, legal, or internal audit normally own (such as investigating employee behavior) requires a different culture and skill set
- For any new mission, decide in advance the scope of authority, the means allowed, the training, and coordination with partners. Sending people out with unclear authority leads either to overreaction or to failing to act when it matters
- Before widening scope, decide the conditions for scaling back or withdrawing

Didier Bigo described the unclear boundary between internal and external security as a "Möbius ribbon," a band twisted so that it has only one surface: someone walking along it moves between both domains without noticing they have crossed a boundary (Ch. 22).

## 6. Watch the side effects of excessive oversight

Regimes that fear coups exploit family, ethnic, and religious loyalties, create parallel military forces loyal to the leadership, set up security agencies that watch each other, and reward loyalty. These strategies reduced coups in Saudi Arabia, Iraq, and Syria, but spread resources thin and hurt the readiness and professionalism of the regular forces (Ch. 16).

Application (by analogy): splitting high-authority teams too finely, having them watch each other, and selecting people for loyalty may prevent a takeover but weaken the actual defense. Make the trade-off between strength of control and defensive capability explicit when choosing.

## 7. Check the relationship between the function and the organization

Schiff's concordance theory holds that military intervention is less likely when political and military elites and the citizenry agree along four dimensions: the social composition of the officer corps, the political decision-making process, the method of recruitment, and military style (Ch. 15).

A gap does not always mean a crisis. The military may hold a certain contempt for societal mores, but so long as it abides by its professional duty to defend the nation, the gap may do no harm. The one potentially harmful gap is between society's admiration for the armed forces and its understanding of them (Ch. 16).

Beliefs inside the military also matter. Core professional values (hierarchy, discipline, expertise) can stay unchanged while role beliefs, the military's conception of its role in politics, change. Officers with a "democratic professionalist" mindset believe they should stay out of politics and fully comply with government orders; those who subscribe to "conditional subordination" maintain that in crises where national interests are imperiled, they have the right to intervene (Ch. 16). In Latin America, professionalization led some militaries to see governments as incompetent and corrupt and themselves as more capable and ethical, setting the stage for intervention (Ch. 16).

Application (by analogy): check whether a belief is growing inside the security function that "in a crisis we can act without waiting for executives." Write emergency authority down in advance, and in all other situations reproduce, through training, a culture of following policy.

## Output

Write in the order facts, analysis, conclusion, recommended actions, and include:
- the authority the function holds and the paths by which it could harm the organization
- the current form of control (objective control, monitoring and sanctions, legitimization, compensation) and how the oversight contact point is staffed
- whether the four components of pre-decision assessment (information sharing, strategic coordination, authorization, structural competence) are present
- signs of scope expansion and their drivers (environment, interests, imitation)
- the trade-off between strength of control and defensive capability
- a clear separation between what the book says (with chapter numbers) and applications to practice (by analogy)

## Source

Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer Nature Switzerland, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0)

Chapters read in full for this skill: Ch. 15 (Dynamic Intersection of Military and Society), Ch. 16 (Civil-Military Relations: What Is the State of the Field), Ch. 22 (The Roles of Military and Civilian Forces in Domestic Security), Ch. 33 (Sociology of the Military), Ch. 41 (Economics, Logistics, and (Human Resources) Management in Military Sciences).
