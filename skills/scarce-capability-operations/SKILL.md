---
name: scarce-capability-operations
description: Use when designing operations for a SOC, CSIRT, or other security team with limited people and tools, covering how to allocate scarce capability, centralize or delegate command, run planned work and rapid response side by side, work with partners, and design alerts and screens, based on military research on operations and the services.
---

# Running operations with scarce capability

This skill draws mainly on Chapters 4 (sea power), 5 (air power and the command of air operations), 8 (joint warfare), and 10 (small militaries and operational art) of the *Handbook of Military Sciences* (A. M. Sookermany, ed., Springer, 2026, CC BY 4.0), with parts of Chapters 29 (human factors in military psychology), 36 (environmental stress), and 43 (logistics). All were read in full and turned into a procedure for designing operations.

Where military findings are applied to security operations, the application is an analogy, and responses must say so.

## When to use it

- Deciding how a small SOC or CSIRT splits people and time across monitoring, investigation, hunting, and response
- Deciding how much judgment the central operations team delegates to business units or site staff
- Running planned work (regular vulnerability remediation, hunt plans) alongside unplanned response
- Working with larger partners such as an MSSP, a parent company, or an industry group
- Reviewing how alert priority is shown and how monitoring screens are laid out

## 1. Think of operational art by function, not by size

Operational art is the art of sequencing and linking tactical actions toward strategic objectives. It was born to move armies of hundreds of thousands (Ch. 10). Yet many militaries with fewer than 100,000 personnel, or with land combat forces of one division or less, have adopted it. Among NATO's 30 members, 20 have land forces of one division or less and 21 have fewer than 100,000 personnel (Ch. 10).

In 2015 the Australian Defence Force adopted a functional definition: linking tactical actions to strategic objectives "regardless of scale." A battalion that sequences tactical actions over time toward a strategic objective is practicing operational art (Ch. 10).

Application (by analogy): even a team of a few people can design its alert handling and patching around the question "toward which objective, and in what order, are these actions building?" Start by checking that the layer linking daily work to strategic objectives is not missing.

The Canadian experience is a warning. New operational-art terminology was applied to describe preexisting tactical actions, a "tactification" of operational art (Ch. 10). When you adopt a new framework, suspect the state in which only the words have changed and the actual behavior has not.

## 2. Write down what you gain and lose by working with larger partners

Small militaries adopted operational art for two reasons (Ch. 10):
- Interoperability: they often operate in coalitions and depend on allies for logistics and strategic lift. Working in coalitions lets them "place a flag on the map" in the larger ally's headquarters, which can bring information sharing and influence.
- Cultural affinity: they see themselves as members of the same professional community as larger militaries. The Canadian Armed Forces accepted debates already settled in the United States with little domestic examination.

The price of interoperability is giving up part of one's decision-making sovereignty, along with the cost. A small military optimized for interoperability is poorly suited to pursue its own national interest when its interests diverge from its allies' (Ch. 10). As one source quoted in the chapter puts it, "interoperability is primarily an issue for the lesser powers" (Ch. 10).

Application (by analogy): when aligning with a large vendor's framework or an MSSP's procedures, list what you gain (information sharing, support, influence) and what you lose (accepting decisions that do not fit you, switching costs). Distinguish whether you are aligning for practical benefit or out of affinity ("it's the industry standard").

Size also has limits. The Nordic and Baltic militaries are unsure how far operational art will help if a large power invades them head-on, and consider shifting to irregular resistance. There is likely a threshold of relative size beyond which more effective application of operational art no longer matters (Ch. 10).

## 3. Control scarce capability centrally, and delegate execution as the situation allows

Air power is always in short supply relative to demand. Ground forces want reconnaissance and close support; air commanders want to gain air superiority and strike strategic targets. Competing demands therefore have to be prioritized and apportioned, "hence the requirement for centralized control." In the British air doctrine the book cites, this prevents aircraft from being inappropriately tasked by uncoordinated users or split up so they cannot be concentrated (Ch. 5).

In North Africa in the Second World War, one reason the US Army struggled was that it parceled out air power piecemeal. The problem was solved by adopting the British arrangement, in which air and ground commanders fully shared plans, capabilities, requests, and priorities (Ch. 5). During the Cold War, NATO avoided the scarcity problem by separating dedicated air defense forces from tactical air forces that planned together with each army group (Ch. 5).

In the Gulf War, a single air component commander controlled all air power and gathered liaison officers from every service. A board reviewed and apportioned the targets nominated by ground commanders, so that every service could feel its interests were considered. The supported commander changed with the phase of the operation (Ch. 5).

Chapter 5 distinguishes three forms of command:

| Form | Suited to | Weakness |
|---|---|---|
| Centralized control, centralized execution | Very high stakes, the most valuable assets, strategic effects | Less tactical flexibility, less responsive to local conditions |
| Centralized control, decentralized execution | Many activities at once, across one or more theaters, where no single entity can see everything; communications may degrade | Requires deliberate design of delegated authority |
| Decentralized control, decentralized execution | Handing control to lower levels for a set period to speed up response | Overall coherence breaks down easily |

Application (by analogy): high-impact decisions such as containment or public disclosure stay central, while first response after detection and routine isolation are delegated to the field. Requests for investigation from outside the team go through an intake and prioritization step, like the targeting board, so requesters can see that their request was considered.

## 4. Run planned work and rapid response side by side

The Gulf War air campaign ran on a six-stage cycle: commander's objectives and guidance, target development and prioritization, capability analysis, force allocation, mission planning and execution, and assessment. It was turned into a 72-hour air operations directive and a 24-hour air tasking order, which could run to 700 pages on busy days. Assessment results fed back into the next cycle and into decisions on moving to the next phase (Ch. 5).

The planning cycle could not keep up with small, mobile targets. In 1991, it took up to 14 hours for information on an Iraqi Scud launcher to reach a pilot. In Kosovo, Serbian forces moved their surface-to-air missiles every few hours, forcing NATO to apportion 30% of every wave of attackers to suppressing air defenses (Ch. 5).

Data links later joined headquarters, sensors, and strike aircraft and shortened the chain from detection to attack. Midway through the Afghanistan campaign, 80% of sorties took off without an assigned target; special forces and airborne reconnaissance spotted targets, and response times averaged 20 minutes (Ch. 5). Dynamic targeting (Find, Fix, Track, Target, Execute, Assess: F2T2EA) runs alongside and inside the planned cycle. A dedicated cell in the air operations center could break into the running tasking order and redirect aircraft (Ch. 5).

Application (by analogy):
- Run regular work (patching, hunting, reviews) on a planning cycle, and feed assessments back into the next cycle
- For unplanned events, create a dedicated role with the authority to break into the planning cycle
- Measure the time from detection to response and find where information stalls
- Consider keeping part of the team on standby without assigned work, to be pointed at events as they arise

## 5. Treat superiority as local and temporary

Corbett observed that the most common situation at sea is that neither side has command. When one side loses command, it does not automatically pass to the other. Command can be general or local, permanent or temporary, and local command is always temporary. However superior a navy is, it cannot completely stop determined raids on commerce (Ch. 4). Air superiority is defined the same way: a local and temporary degree of dominance that allows operations at a given time and place without prohibitive interference (Ch. 5).

Corbett also held that seeking decisive battle is not always the first priority. If an operation needs only local command and time is short, it should not wait for a complete decision (Ch. 4). Mahan's interpreters turned fleet concentration and decisive battle into dogma, and for a long time ignored convoy, which Mahan himself had recognized as an effective way to protect shipping (Ch. 4).

Application (by analogy): instead of "fully protect the network," decide which assets must be held, and for how long. It can be right to move the business forward under local protection without waiting for complete control. A plan that assumes the attacker will be driven out entirely does not match the real state of affairs, in which neither side has command.

## 6. A checklist of functions separates "having" from "doing"

A joint force "is" joint when it includes elements from more than one service. It only "does" jointness when it actively combines instruments of power in some productive way (Ch. 8). The joint functions (seven in US doctrine: intelligence, movement and maneuver, fires, information, protection, sustainment, and command and control; NATO adds civil-military cooperation for eight) are a checklist for checking whether that potential is being realized. They should not be confused with the divisions of a staff; in practice they are carried out by cells and working groups that mix specialists (Ch. 8).

US Army doctrine kept adding elements to combine until the list reached ten, and the 1962 edition cut it back to the original four. For a long time the manuals listed elements without saying how to balance them. The turning point came in the 1968 revision of FM 100–5, which switched from a list of functional elements to the needs those elements must meet (Ch. 8).

Application (by analogy): do not judge a security framework by whether it covers every function; check whether the functions actually connect and produce results. When the list grows too long, go back to the needs it has to meet and reorganize.

The obstacles to jointness are not only between services. In the 1942 Allied landings in North Africa, the barriers between the American and British forces were as high as those between each nation's services. Eisenhower created a post whose only job was to resolve disagreements between services and between allies (Ch. 8). For cross-department response, consider a role whose only job is coordination (by analogy).

The Gulf War is held up as a success of jointness, but critics argue that overwhelming superiority allowed each service's preferences to be accommodated even when inefficient (Ch. 8). When reviewing a successful response, check whether slack in the situation hid problems you missed (by analogy).

## 7. Build logistics and accountability into the plan from the start

Any deployment without a logistics plan is doomed to failure, says the Ministry of Defence document the book cites (MoD 2019). Logistics belongs in planning from the very beginning (Ch. 43). The objective of military logistics is to enable and sustain readiness at the lowest possible overall cost, not profit; in peacetime cost efficiency matters, but when something happens, effectiveness comes before cost (Ch. 43).

The lessons of withdrawal also apply to operational handovers and vendor transitions (by analogy). In the withdrawals from Kosovo, Iraq, and Afghanistan, the biggest challenge after long operations was restoring accountability for property and inventory. Contractors handling government property should have been required to use the military's property management systems and held to the same financial responsibility as units. Accountability is far easier to maintain than to restore once lost (Ch. 43).

Application (by analogy): keep asset inventories, accounts, keys, and log storage locations in a single register, including those held by contractors. Splitting the register makes recovery hard when you migrate or end a contract.

## 8. Fit screens and shifts to human limits

The basic principle of human factors is to fit equipment to its users early in development, rather than building equipment first and making people adapt (Ch. 29). In aircraft instruments, the most important information (attitude, altitude, airspeed) sits in the center of the pilot's view, often in the same spatial relationship across aircraft types, so pilots can develop a habitual cross-check. Slower-changing items sit on the periphery, warnings draw attention when values go out of range, and related instruments are arranged so the eye moves naturally between them (Ch. 29).

Under heat, mental tasks requiring vigilance are the most affected, especially those perceived as boring. Complex tasks involving memory, interpretation, and reasoning also suffer, while simple reaction is less affected (Ch. 36). Above 15,000 feet, hypoxia leaves aircrew unaware of their own performance decline. Symptoms vary between people but appear the same way each time in the same person, so experiencing one's own symptoms once in a controlled environment helps in a real event (Ch. 36).

Application (by analogy):
- Fix the highest-priority indicators in the center of monitoring screens, in the same position across screens
- Build long, monotonous monitoring around rotation and task switching
- Under fatigue or overload, do not rely on people's own assessment of themselves; set two-person checks and handover criteria from outside
- Let people experience overload in training so they know how they personally break down

## Output

Write in the order facts, analysis, conclusion, recommended actions, and include:
- an estimate of capability (people, tools, time) against demand, and where the shortfall is
- what is decided centrally and what is delegated
- the planning cycle, the rapid-response mechanism, and the time from detection to response
- what is gained and lost by working with partners
- register and accountability management, and screen and shift design
- a clear separation between what the book says (with chapter numbers) and applications to practice (by analogy)

## Source

Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer Nature Switzerland, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0)

Chapters read in full for this skill: Ch. 4 (Concept of Sea Power), Ch. 5 (Postmodern Air Power and the Western Way of War), Ch. 8 (Evolution of Joint Warfare), Ch. 10 (Small Militaries and Operational Art: A Strange but Beneficial Pairing), Ch. 29 (History and Development of Military Psychology), Ch. 36 (Environmental Stress in Military Settings), Ch. 43 (Foundational Concepts of Military Logistics).
