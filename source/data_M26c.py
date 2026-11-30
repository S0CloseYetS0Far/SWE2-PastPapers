from qb import *

# Photographed paper (5 photos). The paper itself skips question 8 in Question 1.
# Chapters use the corrected numbering: 4 OOA&D, 5 code quality, 6 dependability, 7 security.
S = "M26c"
src(S, "Midterm — 1st Semester 2026 (11 Nov 2026)", "Exams/Midterm/2026/midterm_1st_2026(11Nov2026)/", legacy=False)

mcq("M26c-1-1", 1, 8, "Layered approach",
    "In the layered approach to Software Engineering, which layer directly supports the \"Process\" layer?",
    ["Quality Focus", "Tools", "Methods", "Testing"], "c",
    "Introduction slide 8 (A Layered Approach): focus on quality → process → \"<b>Methods provide support for process</b> (OO)\" → \"Tools provide support for methods (.net)\". Tools support methods, not the process directly.",
    S, "Q1.1 (photo 1)")
mcq("M26c-1-2", 1, 9, "Maintenance types",
    "During the Maintenance phase of the software life cycle, modifying the software to accommodate a platform change is known as:",
    ["Corrective maintenance", "Adaptive maintenance", "Enhancement (Perfective) maintenance", "Preventive maintenance"], "b",
    "Introduction slide 9: \"Corrective — fix uncovered defect; <b>Adaptive — platform change</b>; Enhancement — perfective, additional functionality; Preventive — re-engineering, make system more maintainable.\"",
    S, "Q1.2 (photo 1)")
mcq("M26c-1-3", 1, 15, "Quality = fitness for use",
    "In the context of Software Quality, how is \"Quality\" fundamentally defined as:",
    ["Zero defects in production", "Fitness for use", "Passing 100% of exhaustive tests", "Strict adherence to the Waterfall model"], "b",
    "Introduction slide 15: \"Quality == '<b>fitness for use</b>'\".",
    S, "Q1.3 (photo 1)")
mcq("M26c-1-4", 2, 5, "Software management distinctions",
    "Which of the following is highlighted as a key distinction of software project management compared to other types of engineering management?",
    ["The product is tangible and easily inspected.", "Software processes are standardized across all organizations.",
     "The product is intangible, and many software projects are 'one-off' projects.", "Software development is rarely subject to budget or schedule constraints."], "c",
    "Project management slide 5 (Software management distinctions): \"<b>The product is intangible</b>\" (software cannot be seen or touched) and \"<b>Many software projects are 'one-off' projects</b>\". Processes are <i>variable and organization specific</i>, not standardized.",
    S, "Q1.4 (photo 1)")
mcq("M26c-1-5", 2, 8, "Risk categories",
    "In risk management, a risk that affects the quality or performance of the software being developed is categorized as a:",
    ["Project risk", "Product risk", "Business risk", "Schedule risk"], "b",
    "Project management slide 8: project risks affect schedule or resources; \"<b>Product risks affect the quality or performance of the software being developed</b>\"; business risks affect the organisation.",
    S, "Q1.5 (photo 1)")
mcq("M26c-1-6", 2, 18, "Risk management strategies",
    "Reorganizing a team so that there is more overlap of work—ensuring people understand each other's jobs in the event of staff illness—is an example of a risk strategy aimed at:",
    ["Managing people/staff illness risk", "Ignoring the risk", "Resolving database performance issues", "Preventing organizational restructuring"], "a",
    "Project management slide 18 (Strategies to help manage risk): <b>Staff illness</b> → \"Reorganize team so that there is more overlap of work and people therefore understand each other's jobs.\"",
    S, "Q1.6 (photo 1)")
mcq("M26c-1-7", 2, 10, "Risk management process order",
    "What is the correct order of the risk management process?",
    ["Planning → Identification → Monitoring → Analysis", "Identification → Analysis → Planning → Monitoring",
     "Analysis → Identification → Planning → Monitoring", "Identification → Planning → Analysis → Monitoring"], "b",
    "Slide 10: 1- Risk identification, 2- Risk analysis, 3- Risk planning, 4- Risk monitoring.",
    S, "Q1.7 (photo 2)")
mcq("M26c-1-9", 2, 30, "Group cohesiveness",
    "Which of the following is a recognized advantage of a cohesive software development group?",
    ["Knowledge is guarded by individual experts to ensure job security.", "Inhibitions caused by ignorance are increased.",
     "Group quality standards can be developed by the group members, and continuity is maintained if a member leaves.",
     "Only the original creator of a program is allowed to fix defects in it."], "c",
    "Project management slide 30 (advantages of a cohesive group): \"<b>Group quality standards can be developed by the group members</b>\" and \"Knowledge is shared. <b>Continuity can be maintained if a group member leaves</b>.\" The other options contradict the slide: knowledge is shared, inhibitions are <i>reduced</i>, and members fix problems irrespective of who created the program.",
    S, "Q1.9 (photo 2)")
mcq("M26c-1-10", 2, 21, "Risk indicators",
    "In Risk Monitoring, \"Failure to meet agreed schedule\" and \"Failure to clear reported defects\" are potential indicators of which risk type?",
    ["Organizational risk", "Technology risk", "People risk", "Estimation risk"], "d",
    "Project management slide 21 (Risk indicators): <b>Estimation</b> → \"Failure to meet agreed schedule; failure to clear reported defects.\" People → poor morale, staff turnover; Organizational → gossip, lack of action by senior management; Technology → late hardware, many reported technology problems.",
    S, "Q1.10 (photo 2)")

TF = [
    (1, "The quality management team should be part of the software development team so they can be directly influenced by day-to-day software development issues.", False, 4,
     "Slide 4: \"The quality team should be <b>independent from the development team</b> so that they can take an objective view of the software. This allows them to report on software quality <b>without being influenced</b> by software development issues.\""),
    (2, "There is often a tension between customer quality requirements (such as efficiency and reliability) and developer quality requirements (such as maintainability and reusability).", True, 8,
     "Slide 8: \"There is a tension between customer quality requirements (efficiency, reliability, etc.) and developer quality requirements (maintainability, reusability, etc.)\""),
    (3, "In process-based quality, if the assessed product quality is \"OK,\" the next step in the cycle is to standardize the process.", True, 14,
     "Slide 14 (Process-based quality diagram): Define process → Develop product → Assess product quality → Quality OK? <b>Yes → Standardize process</b>; No → Improve process (and develop again)."),
    (4, "It is possible for a software system to be optimized for all quality attributes simultaneously (e.g., robustness and performance).", False, 12,
     "Slide 12: \"It is <b>not</b> possible for any system to be optimized for all of these attributes — for example, improving robustness may lead to loss of performance.\""),
    (5, "Dynamic product metrics are collected by measurements made of the system representations (such as design or code) and help assess complexity, understandability, and maintainability.", False, 29,
     "Slide 29: that describes <b>static</b> metrics (\"collected by measurements made of the system representations\"; they help assess complexity, understandability and maintainability). Dynamic metrics are collected from a program <b>in execution</b> and help assess efficiency and reliability."),
    (6, "In static software product metrics, a high value for \"fan-in\" means that a function X is tightly coupled to the rest of the design, and changes to X will have extensive knock-on effects.", True, 31,
     "Slide 31 (Fan-in/Fan-out): \"A high value for fan-in means that X is tightly coupled to the rest of the design and changes to X will have extensive knock-on effects.\""),
    (7, "Under agile shared good practices, \"Check before check-in\" means programmers are responsible for organizing their own code reviews with other team members before checking code into the build system.", True, 17,
     "Slide 17 (Shared good practice): \"<b>Check before check-in</b> — Programmers are responsible for organizing their own code reviews with other team members before the code is checked in to the build system.\""),
    (8, "According to the relationships between internal and external software attributes, the \"Program size in lines of code\" is an external quality attribute.", False, 27,
     "Slide 27 (relationships diagram): \"Program size in lines of code\" is in the <b>internal attributes</b> column. The external quality attributes are maintainability, reliability, reusability and usability."),
    (9, "A lower value for a document's Fog index indicates that the document is more difficult to understand.", False, 32,
     "Slide 32: \"The <b>higher</b> the value of a document's Fog index, the <b>more difficult</b> the document is to understand.\" A lower value means it is easier."),
    (10, "In Scrum, quality issues and problems may be discussed during a sprint review meeting held after each iteration of the software is completed.", True, 18,
     "Slide 18 (Reviews and agile methods): \"In Scrum, there is a review meeting after each iteration of the software has been completed (a <b>sprint review</b>), where quality issues and problems may be discussed.\""),
]
for n, q, a, sl, e in TF:
    tf("M26c-2-%d" % n, 3, sl, "Quality management T/F", q, a, e, S, "Q2.%d (photo 3)" % n)

short("M26c-3A", 5, 7, "Why readable code",
      "Why is readability and understandability important for code quality?",
      "Because <b>maintenance is the most expensive part of a software's lifetime</b> and fixes are harder once the code is in production. "
      "We don't know what changes will be needed in the future or <b>who will make them</b>, so the code must be readable and understandable by anyone. "
      "Spending a little more time now to make it readable is better than struggling later, wasting a lot of time, or even having to re-write it.",
      "Source Code Quality slide 7 (Why?): \"Maintenance is what most expensive in software life time. Once in production it is harder to apply fixes. … Better to spend a bit more time now to make it readable and understandable by anyone, than struggle later with the risk of wasting a lot time, or even having re-write.\"",
      S, "Q3 Part A (photo 4)")
short("M26c-3B", 5, "12–16, 23, 27–29", "Refactor for readability",
      "The following code snippet is intended to compute and return the square of a given number. Rewrite the code to improve its readability by applying good coding practices of <b>code structure</b> and <b>code documentation</b>.<pre>double f(double x)\ndouble r=x*x;\nreturn r;</pre>",
      "<pre>/**\n * Computes the square of a number.\n * @param number  the value to square\n * @return        number multiplied by itself\n */\ndouble computeSquare(double number) {\n    double square = number * number;\n    return square;\n}</pre>",
      "Code structure: meaningful identifiers — the function name is a verb (<code>computeSquare</code>), variables are nouns (<code>number</code>, <code>square</code>) (slides 12–16); be explicit with curly brackets and consistent indentation (slide 23). "
      "Documentation: use a standard such as JavaDoc describing what the code does, its parameter and its return value (slides 27–29).",
      S, "Q3 Part B (photo 4)")

short("M26c-4A", 6, "6, 7", "Match dependability terms",
      "Match each definition in column B with the correct term in column A by writing the corresponding term number in the answer column.<br>"
      "<b>Column A:</b> 1. Dependability · 2. Availability · 3. Reliability · 4. Safety · 5. Security · 6. Resilience"
      + table(["#", "Column B (definition)"], [
          ["a", "The ability of the system to deliver services as specified."],
          ["b", "The ability of the system to resist and recover from damaging events."],
          ["c", "The ability of the system to operate without catastrophic failure."],
          ["d", "The ability of the system to operate as users expected during normal use, ensuring the user's trust in the system."],
          ["e", "The ability of the system to deliver services when requested."],
          ["f", "The ability of the system to protect itself against deliberate or accidental intrusion."]]),
      table(["Definition", "Ans#"], [
          ["a) deliver services as specified", "<b>3</b> Reliability"],
          ["b) resist and recover from damaging events", "<b>6</b> Resilience"],
          ["c) operate without catastrophic failure", "<b>4</b> Safety"],
          ["d) operate as users expect, user's trust", "<b>1</b> Dependability"],
          ["e) deliver services when requested", "<b>2</b> Availability"],
          ["f) protect against deliberate or accidental intrusion", "<b>5</b> Security"]]),
      "Dependability slide 7 (principal dependability properties diagram) gives these exact definitions: availability — deliver services when requested; reliability — deliver services as specified; safety — operate without catastrophic failure; security — protect itself against deliberate or accidental intrusion; resilience — resist and recover from damaging events. "
      "Slide 6: dependability \"reflects the user's degree of trust in that system … that it will operate as users expect\".",
      S, "Q4 Part A (photo 5)")
short("M26c-4B", 6, "23, 24, 26", "POFOD, ROCOF, availability",
      "A university registration system processes 4,000 registration requests per day. During a 24-hour period, the system experienced 18 failures (10 caused by system crashes and 8 due to wrong registration processing). Each system crash requires 7 minutes to recover.<br>"
      "1) Calculate the POFOD (Probability of Failure on Demand).<br>2) Calculate the ROCOF (Rate of Occurrence of Faults) per minute.<br>3) Calculate the Availability of the system.",
      "1) POFOD = failures / requests = 18 / 4000 = <b>0.0045</b><br>"
      "2) One day = 24 × 60 = 1440 minutes → ROCOF = 18 / 1440 = <b>0.0125 failures per minute</b><br>"
      "3) Only the 10 crashes make the system unavailable: downtime = 10 × 7 = 70 min.<br>Availability = (1440 − 70) / 1440 = 1370 / 1440 = <b>0.951</b> (≈ 95.1%)",
      "Slide 23: POFOD = failures / requests. Slide 24: ROCOF = failures over a period of time. Slide 26: availability = uptime / total time; it takes repair and restart time into account but \"does not tend to take incorrect computations (partial failures) into account\" — so the 8 wrong-processing failures add no downtime, and the question only gives a recovery time for crashes.",
      S, "Q4 Part B (photo 5)")
