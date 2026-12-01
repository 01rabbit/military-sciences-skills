---
name: people-and-hybrid-org
description: Use when designing nudges that raise security awareness or completion rates for procedures, analyzing attrition, hiring, and workforce data, or designing and reviewing organizations that mix employees, contractors, part-timers, and outside vendors, based on military personnel and organization research.
---

# Influencing behavior and designing hybrid organizations

This skill draws on Chapters 31 (behavioral economics), 32 (workforce analytics), 44 (hybrid organizing), and 46 (human resource management) of the *Handbook of Military Sciences* (A. M. Sookermany, ed., Springer, 2026, CC BY 4.0). For Chapter 46, the sections on theory, practice, and challenges were read; the opening sections on the history and definition of HRM were not.

The research in these chapters concerns the military. Applying it to companies and security organizations is an analogy, and responses must say so.

## When to use it

- Raising rates of phishing reports, patching, MFA enrollment, training completion, or survey response
- Understanding attrition, vacancies, hiring, and development through data, and planning from it
- Designing or reviewing teams that mix employees, contractors, part-timers, and outside vendors, or the relationship between specialist teams and regular operations
- Finding why collaboration across organizations (vendors, industry groups, public-private partnerships) is not working

## A. Interventions that change behavior (Ch. 31)

### Premise

Human judgment runs on a fast, intuitive System 1 and a slow, deliberate System 2. People do not always choose rationally, and their irrationality is predictable. Changing how options are presented (choice architecture) changes decisions (Ch. 31).

### Identify which heuristics are at work

First look at which heuristics drive the target behavior (Ch. 31):
- Anchoring and adjustment: being pulled toward a salient number, even an irrelevant one
- Availability: judging things you see often, for example in the news, to be more common than they are
- Representativeness: defaulting to stereotypes and judging by similarity to a prototype
- Loss aversion: feeling losses more strongly than equivalent gains
- Status quo bias: sticking with the familiar option
- Framing and priming: the same information lands differently depending on how it is presented
- The spotlight effect: believing your actions are more visible to others than they are
- Following the herd: conforming to a perceived norm
- Optimism: underestimating cost, time, and complexity

### Types of intervention

Chapter 31 lists the following types of intervention (many of its examples are untested proposals):
- Provide information: in a Canadian Armed Forces social media recruiting trial, a myth-busting message that 9 out of 10 women pass basic training drew clicks from over 3% of visitors, well above the Canadian government's typical social media average of about 1%
- Attract attention
- Persuade
- Appeal to reciprocity
- Show social norms: show what others are doing
- Add a personal touch
- Change the default: turn opt-in into opt-out

As a guide to choosing: a review of nudges targeting alcohol and tobacco use found that effective nudges used defaults to engage people automatically, while ineffective ones tried to change behavior indirectly, for example through advertisements or materials people had to pay attention to (Ch. 31). For survey response, email reminders that set a deadline and carried endorsement from senior leadership appeared to be effective (Ch. 31). The perceived authority of the messenger, and a messenger similar to the recipient, also affect the result (Ch. 31, citing the MINDSPACE framework and related research).

### Have a sense of scale

The Canadian Armed Forces ran a randomized controlled trial on 3,336 applicants whose files had been flagged as inactive, sending three versions of an email that differed only in the sender's gender. The emails led to 1,786 visits to the CAF website and 152 applicants reopening their applications; across all the messaging trials, about 5% reopened (Ch. 31). In a Canada Revenue Agency trial of letters, web page visits rose slightly, but the amounts declared and the number of amended returns did not change (Ch. 31). Nudge effects are small and sometimes do not reach the target behavior. In the British Army Reserve, improving the customer relationship management system and emails nearly doubled the proportion of candidates who completed the process (Ch. 31).

Application (by analogy): for security awareness programs, measure the target behavior itself (reports, setting changes) rather than training completion, and use a comparison group to measure the effect.

### Conditions to respect

Nudges are unintrusive, low-cost interventions that do not restrict freedom of choice. People support nudges when they see the purpose as legitimate and in line with the public's interests and values (Ch. 31). Nudges do not replace conventional policies and rules that appeal to deliberate thinking; they complement them (Ch. 31).

## B. Workforce data analysis (Ch. 32)

### How to proceed

Chapter 32 combines the standard data-mining process (CRISP-DM) with a design science research framework into the following phases. Phases can run in parallel and loop back.
1. Business understanding: define the question, and understand the end user's perspective and how the results will be used
2. Data understanding: check completeness, quality, and limitations
3. Data preparation: often 50%–70% of a project's time and effort
4. Design, development, and demonstration: revisit the plan against the prepared data and check that it can be delivered on time
5. Evaluation: check that the results "look right," and find the cause of any unexpected behavior. Weigh whether more accuracy is worth the effort
6. Deployment: separate the report for the client from the technical report for other analysts. Validate forecasts afterward against what actually happened

### Pitfalls

- Fragmented systems that are hard to integrate, access permissions that cannot be obtained, data lost with each system upgrade (Ch. 32)
- Reading historical data without knowing about policy or operational changes. In 2010, a civilianization program in the New Zealand Defence Force led to a larger-than-expected increase in attrition, and in 2012 attrition fell after changes to improve retention. Using past attrition rates in a model without accounting for such changes leads to error. Codes also change meaning, and data can be missing for procedural reasons (Ch. 32)
- Comparing numbers with different definitions. Countries calculate attrition rates differently, so they cannot be compared directly (Ch. 32)
- Over-elaboration. Overly detailed models do not help answer the question and are computationally heavy. Charts or spreadsheet models are often enough (Ch. 32)
- Treating new tools as a "silver bullet." The best advice comes from working with decision makers, planners, and subject matter experts (Ch. 32)

### Choosing methods

- Describing attrition: attrition rates by years of service, survival analysis, logistic regression (Ch. 32)
- Forecasting attrition: choose by forecast horizon, how much historical data is available, and how the results will be used (Ch. 32)
- Intake planning: simple interactive tools that give instantly updated "what-if" results, covering entry points by occupation, training success rates, durations, and capacities, and budget or ceiling constraints, are useful (Ch. 32)
- Organization structure and development flows: system dynamics to see aggregate flows and feedback, discrete event simulation for operational questions that track individual attributes, Markov chains for probabilistic flows (Ch. 32)

When handling personnel data, respect privacy and be transparent about analysis, storage, and protection (Ch. 46, which cites the GDPR).

## C. Attracting and keeping people (Ch. 46)

- Fit the context: how well HR practices work depends on context such as size, technology, and labor relations (contingency theory). Existing HR systems set the range of strategies that can be carried out (Ch. 46)
- Limits of the internal labor market: hiring at entry level and filling senior positions by internal promotion builds loyalty and commitment but suits stable environments. Fast-changing environments need systems that assume movement to and from the external labor market (Ch. 46)
- What motivates younger people: work-life balance, training and development opportunities, a good working atmosphere, helping others, and working with diverse people matter more than pay and benefits (Ch. 46)
- Competition for technical talent: technical roles in drones, cyber, and AI compete with the private sector for the same people. Treat acquisition, development, deployment, and retention as one system (Ch. 46)
- Diversity: hiring more people from diverse groups is not enough; the organization's culture, including the tolerance and attitudes of serving staff, must also change (Ch. 46)
- Organizational learning: gather data from inside and outside, exchange different views in open dialogue, and use new knowledge to solve problems (Ch. 46)

## D. Designing hybrid organizations (Ch. 44)

### What hybridity is

Organizational hybridity is the mixing of core elements that would not normally go together: identities, organizational forms, and institutional logics (Ch. 44). The benefits are resources, innovation, and creativity; the drawbacks are internal conflict, conflicts of interest, competition, and loss of external legitimacy (Ch. 44).

### Five military hybrids and their security counterparts

Chapter 44 names five new forms of hybridity in the military. The right-hand column is an application (by analogy).

| Military hybrid (Ch. 44) | Problems the book names | Security counterpart |
|---|---|---|
| Regular and special forces | Different time horizons and secrecy; special forces trust only their own. Information does not flow even between adjacent headquarters, and units do not know what the others are doing in the same area. The more secrecy, the weaker civilian control. Competition for budgets and cultural friction | Red teams or threat hunting teams and regular SOC operations |
| Multinational forces | Different views of security (an "absolutist" view that stresses eliminating threats, and a "pragmatist" view that sees the military as one instrument among several) lead to disputes over goals, capabilities, and prestige, and ambiguous decision making | Multi-site, multinational security teams |
| Civil-military cooperation | Conflicts over the division of domains, goals, how force is shown, and how things should be fixed | Public-private partnerships, ISACs, joint response with client companies |
| Professionals, reservists, and civilians | Reservists are strong on innovation and weak on stability; perceived fairness among people on different terms | Employees, contractors, and part-timers |
| Public and private (private military companies) | Flexibility and off-budget procurement, against the risk of refusal to cooperate and conflicts of interest | Dependence on outside vendors, MSSPs, and cloud providers |

A Dutch case shows a conflict of interest playing out. A reserve officer who worked as an IT expert for a commercial company was deployed to Afghanistan and asked to inventory the IT systems in the area of operations and suggest improvements. His recommendations were well received by the military and the Ministry of Defence, until a TV documentary presented the case as unwanted intermingling of commercial and public interests, saying his recommendations favored his employer. Almost in panic, the minister of defense ordered a legal investigation and immediately stopped working with his company. Other IT companies became reluctant to work with the defense organization. The officer was discharged, though neither he nor his company was found guilty of fraud. The crisis ruined public-private cooperation in defense IT (Ch. 44). You need a mechanism to disclose and manage the interests of part-timers and contractors in advance (by analogy).

The barriers to collaboration include reluctance to share information, lack of trust, lack of mutuality and symmetry, and doubts about whether benefits, costs, and risks are fairly shared (Ch. 44, citing research on extended enterprises). Civil-military cooperation means separate interests but aligned action; trust and control look like opposites but can work as complements that reinforce each other (Ch. 44).

### Three ways to cope

Chapter 44 names three:
1. Multiple governance: choose one logic; integrate the different elements into a new form (which brings tension); or differentiate, letting units run on different logics (close to ambidexterity, being good at stable exploitation and innovative exploration at the same time). Differentiation alone cannot handle situations where people move across units
2. Changing who is in the organization: organizations change more by changing who is in them than by changing the people in them (Pfeffer). In Helmand, British forces made a successful shift in approach when a newly arrived brigade with experience in peacekeeping, stabilization, and civilian domains took over (Ch. 44, citing King). Movement of people between units also helps
3. Living with paradox: treat paradoxes of learning (breaking past understanding to create new knowledge), organizing (balancing opposing forces), and belonging (cohering by valuing diversity) as prompts to examine your own routines and defensive reactions (including panic), and turn tension into opportunity

## Output

Write in the order facts, analysis, conclusion, recommended actions, and include:
- the behavior to change, or the HR question to answer
- the type of intervention and how its effect will be measured (comparison group, metric)
- a plan for each phase of the data analysis, and the limits of the data
- the type of hybridity, the problems it produces, and the way of coping chosen
- a clear separation between what the book says (with chapter numbers) and applications to practice (by analogy)

## Source

Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer Nature Switzerland, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0)

Chapters read for this skill: Ch. 31 (Behavioral Economics in Military Personnel Research and Policy), Ch. 32 (Military Workforce Analytics), and Ch. 44 (Hybrid Organizing in the Military Domain) in full; Ch. 46 (Human Resource Management for Military Organizations: Challenges and Trends), sections on theory, practice, and challenges.
