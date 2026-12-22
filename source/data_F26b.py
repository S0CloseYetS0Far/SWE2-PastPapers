from qb import *

# Digitized copy (5 pages). Question 2 has no visible item 9 and two items numbered 10.
S = "F26b"
src(S, "Final — 2nd Semester 2026", "Exams/Final/2026/Final_2nd_2026.pdf", legacy=False)

TF = [
    (1, "The four stages of the risk management process are risk identification, risk analysis, risk planning, and risk monitoring.", True, 10, "Risk management process",
     "Slide 10: 1- Risk identification, 2- Risk analysis, 3- Risk planning, 4- Risk monitoring."),
    (2, "Because software is intangible, project managers can easily monitor progress by looking at the physical artifacts being constructed.", False, 5, "Software management distinctions",
     "Slide 5: \"The product is intangible. Software cannot be seen or touched. Software project managers <b>cannot see progress</b> by simply looking at the artefact that is being constructed.\""),
    (3, "Contingency plans are designed to reduce the probability that a risk will arise.", False, 17, "Risk planning strategies",
     "Slide 17: that is an <b>avoidance strategy</b>. \"If the risk arises, contingency plans are plans to <b>deal with</b> that risk.\""),
    (4, "Poor staff morale and high staff turnover are potential indicators of people-related risks.", True, 21, "Risk indicators",
     "Slide 21 (Risk indicators): <b>People</b> → \"Poor staff morale; poor relationships amongst team members; high staff turnover.\""),
    (5, "Business risks affect the quality or performance of the software being developed.", False, 8, "Risk categories",
     "Slide 8: that is a <b>product risk</b>. \"Business risks affect the organisation developing or procuring the software.\""),
    (6, "Task-oriented, self-oriented, and interaction-oriented are three personality types that should be considered when motivating people.", True, 27, "Personality types",
     "Slide 27: \"Motivation should also take into account different personality types: Task-oriented; Self-oriented; Interaction-oriented.\""),
    (7, "Minimization strategies aim to reduce the probability that a risk will arise.", False, 17, "Risk planning strategies",
     "Slide 17: minimisation strategies reduce the <b>impact</b> of the risk on the project or product. <b>Avoidance</b> strategies reduce the probability."),
    (8, "A task-oriented person is motivated mainly by the presence and actions of co-workers.", False, 27, "Personality types",
     "Slide 27: that is <b>interaction-oriented</b>. For a task-oriented person \"the motivation for doing the work is the work itself\"."),
]
for n, q, a, sl, tp, e in TF:
    tf("F26b-1-%d" % n, 2, sl, tp, q, a, e, S, "Q1.%d" % n, 1)

also("F26a-1-1", S, "Q2.1", 1)
mcq("F26b-2-2", 3, "29, 30, 32", "Static vs dynamic metrics",
    "In the context of software measurement, what is an example of a static metric?",
    ["Response time of a system", "Number of failures during execution", "Cyclomatic complexity of a component", "Memory usage at runtime"], "c",
    "Slide 32 lists <b>cyclomatic complexity</b> among the static software product metrics. Slide 29: static metrics are measured on the system representations, dynamic metrics on a program <b>in execution</b>. Slide 30 gives response time and number of failures as dynamic examples; runtime memory usage is also measured during execution.",
    S, "Q2.2", 1)
mcq("F26b-2-3", 3, 20, "Pair programming weaknesses",
    "What is a weakness of pair programming?",
    ["It is too expensive", "It requires too much documentation", "It slows down compilation", "Mutual misunderstandings between pair members"], "d",
    "Slide 20 (Pair programming weaknesses): \"<b>Mutual misunderstandings</b> — both members of a pair may make the same mistake in understanding the system requirements.\" The others are pair reputation and working relationships.",
    S, "Q2.3", 2)
mcq("F26b-2-4", 3, "15, 16", "Quality culture",
    "What is the purpose of a quality culture?",
    ["Strict adherence to deadlines only", "Everyone taking responsibility for quality", "Maximizing profits", "Minimizing documentation"], "b",
    "Slide 15: in a 'quality culture' everyone responsible for software development is committed to achieving a high level of product quality. Slide 16: \"all team members <b>feel responsible for software quality</b>\".",
    S, "Q2.4", 2)
mcq("F26b-2-5", 3, 21, "Agile QM and large systems",
    "In large systems developed for external customers, why might agile quality management be impractical?",
    ["Customers may have their own quality processes, and distributed teams require more formal communication", "Agile is always faster",
     "Agile does not allow testing", "Agile requires no documentation at all"], "a",
    "Slide 21 (Agile QM and large systems): a large customer \"<b>may have its own quality management processes</b>\", and with several geographically distributed teams \"<b>informal communications may be impractical</b>\". Agile uses <i>minimal</i> documentation, not none, so D is wrong.",
    S, "Q2.5", 2)
mcq("F26b-2-6", 5, 10, "SRP",
    "According to the Single Responsibility Principle (SRP), functions should:",
    ["Receive only one parameter", "Do one thing and do it well", "Called/used only once in a program", "Shouldn't be recursive"], "b",
    "Slide 10: \"Functions should <b>do one thing. They should do it well.</b> They should do it only.\" (Robert C. Martin)",
    S, "Q2.6", 2)
mcq("F26b-2-7", 3, 32, "Fog index",
    "The Fog index measure is described as:",
    ["The complexity of control logic in a program", "The depth of nesting of if-statements",
     "The number of functions calling another function", "The average length of words and sentences in documents"], "d",
    "Slide 32: the Fog index is \"a measure of the <b>average length of words and sentences in documents</b>\". A = cyclomatic complexity, B = depth of conditional nesting (slide 32), C = fan-in (slide 31).",
    S, "Q2.7", 2)
mcq("F26b-2-8", 5, 31, "Program correctness",
    "What is a \"correct\" program?",
    ["One that compiles without errors", "One that does exactly what its designers and users intend it to do", "One that has no comments", "One that is never tested"], "b",
    "Slide 31: \"A 'correct' program is one that <b>does exactly what its designers and users intend it to do</b> – no more and no less.\" (A <i>formally</i> correct program is one whose correctness can be proved mathematically.)",
    S, "Q2.8", 2)
also("F26a-1-10", S, "Q2.10", 2)
mcq("F26b-2-10b", 5, 7, "Why maintenance is expensive",
    "According to the chapter of Code Quality, maintenance is expensive because:",
    ["Code is always perfect", "In production, fixes are harder to apply", "No one reads code", "Maintenance tools are costly"], "b",
    "Slide 7 (Why?): \"Maintenance is what most expensive in software life time. <b>Once in production it is harder to apply fixes.</b>\"",
    S, "Q2.10 (second question numbered 10)", 2)

also("M25b-4A-1", S, "Q3 Part 1.1", 4)
short("F26b-3-2", 6, 23, "Meaning of POFOD",
      "A shipping company system that processes shipping orders has POFOD = 0.0002.<br>a) What does POFOD stand for?<br>b) What does that number (0.0002) mean as a reliability measure?",
      "a) <b>Probability of Failure on Demand</b> — the likelihood that a service request will result in a system failure.<br>"
      "b) <b>2 out of every 10,000</b> shipping-order requests (1 in 5,000) are likely to result in a failure.",
      "Slide 23: POFOD = failures / requests over a period; \"POFOD = 0.001 means that 1 out of 1000 service requests result in a failure\". So 0.0002 = 2 / 10,000.",
      S, "Q3 Part 1.2", 4)
short("F26b-3-3", 7, "12, 15, 39, 40, 44", "Match security terms",
      "Match each definition with the correct Security Engineering term by writing its number.<br>"
      "<b>Terms:</b> 1 Fail securely · 2 Control · 3 Integrity · 4 Log User Actions · 5 Attack · 6 Vulnerability · 7 Operational Security · 8 Security Validation · 9 Modification Threat · 10 Interception Threat · 11 Use Redundancy and Diversity"
      + table(["", "Definition"], [
          ["a", "A weakness in a computer-based system that may be exploited to cause loss or harm."],
          ["b", "Establish a team to breach/violate the security of the system by simulating attacks on the system."],
          ["c", "A protective measure that reduces a system's vulnerability."],
          ["d", "Can allow an attacker to alter/tamper with a system asset."],
          ["e", "Maintaining multiple copies of data and using diverse infrastructure to reduce security risks."],
          ["f", "A security design principle that if systems fail, ensure that sensitive information cannot be accessed by unauthorized users."]]),
      table(["Definition", "Term"], [
          ["a", "<b>6</b> Vulnerability"], ["b", "<b>8</b> Security Validation"], ["c", "<b>2</b> Control"],
          ["d", "<b>9</b> Modification Threat"], ["e", "<b>11</b> Use Redundancy and Diversity"], ["f", "<b>1</b> Fail securely"]]),
      "Slide 12: vulnerability and control definitions. Slide 44: penetration testing (a team simulates attacks) is a <b>security validation</b> technique. Slide 15: modification threats let an attacker tamper with a system asset. Slide 40: use redundancy and diversity to reduce risk. Slide 39: fail securely.",
      S, "Q3 Part 2", 4)

# Same shape as the CFG on Testing slide 29: loop test with an if inside the body.
CFG = ('<svg viewBox="0 0 300 330" width="260" role="img" aria-label="Control flow graph: 1 to 2, 2 to 3 if true, 2 to 6 if false, 3 to 4 if true, 3 to 5 if false, 4 to 5, 5 back to 2" '
       'fill="none" stroke="currentColor" stroke-width="1.5" font-family="sans-serif" font-size="14" style="display:block;max-width:100%;margin:.5rem 0">'
       '<defs><marker id="f26bArrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="currentColor" stroke="none"/></marker></defs>'
       + "".join('<circle cx="%d" cy="%d" r="16"/><text x="%d" y="%d" text-anchor="middle" fill="currentColor" stroke="none">%d</text>' % (x, y, x, y + 5, n)
                 for n, x, y in [(1, 130, 38), (2, 130, 98), (3, 130, 168), (4, 200, 228), (5, 130, 288), (6, 240, 98)])
       + '<g marker-end="url(#f26bArrow)">'
       + "".join('<path d="%s"/>' % p for p in [
           "M130 2V21", "M130 54V81", "M130 114V151", "M146 98H223", "M142 179L187 217", "M188 239L143 278", "M130 184V271", "M114 288H50V98H113", "M256 98H292"])
       + '</g><g fill="currentColor" stroke="none">'
       '<text x="136" y="137">T</text><text x="178" y="91">F</text><text x="170" y="192">T</text><text x="116" y="232">F</text></g></svg>')
short("F26b-4-1", 8, "15, 16, 20–29", "CFG, cyclomatic complexity, paths",
      "Given is the following function code:<pre>public static void print_Even_Numbers(int n) {\n    // Loop from 1 to n\n    for (int i = 1; i &lt;= n; i++) {\n        // Check if the current number is even\n        if (i % 2 == 0) {\n            System.out.println(i); // Print the even number\n        }//end if\n    }//end loop\n}</pre>"
      "1) Draw the control flow graph for the given code.<br>2) Calculate the cyclomatic complexity.<br>3) Find the independent paths set.",
      "1) <b>Nodes:</b> 1 = <code>i = 1</code> · 2 = <code>i &lt;= n</code>? · 3 = <code>i % 2 == 0</code>? · 4 = print i · 5 = <code>i++</code> · 6 = end" + CFG +
      "2) V(G) = E − N + 2 = 7 − 6 + 2 = <b>3</b> (check: 2 predicates, nodes 2 and 3, + 1 = 3; or 3 regions)<br>"
      "3) <b>[1-2-6]</b> · <b>[1-2-3-5-2-6]</b> · <b>[1-2-3-4-5-2-6]</b>",
      "This is the same graph shape as the slides' minimum-element example (slides 22–29), which also has V(G) = 3 and these three basis paths. A <code>for</code> loop is split into its start (1), test (2) and increment (5). "
      "E counts the 7 arcs between nodes, not the entry and exit arcs. The basis set is not unique (slide 27). To run them: n = 0 follows path 1 and n = 1 follows path 2; node 4 is first reached with n = 2, after one odd pass through the loop.",
      S, "Q4 Part 1", 4)
short("F26b-4-2", 8, "43, 44, 50, 54", "Equivalence partitions — single value",
      "A method checkAge() accepts values only equal to 18 (X = 18).<br>1) Identify the equivalence partitions.<br>2) List the values to be tested (test data).<br>3) Is the equivalence partitions technique used for white-box or black-box testing?",
      "1) Three partitions: <b>X &lt; 18</b> (invalid) · <b>X = 18</b> (valid) · <b>X &gt; 18</b> (invalid)<br>2) <b>17, 18, 19</b><br>3) <b>Black-box</b> testing",
      "Slide 50: \"If the component specifies a single value [X]\" there are three partitions: below X (invalid), X (valid), above X (invalid). Boundary values are just below, on and just above the value (slide 54 rule with min = max = 18). Slide 44 lists equivalence partition as a black-box technique.",
      S, "Q4 Part 2", 5)

short("F26b-5-1", 9, "4, 5", "Advantage of formal specification",
      "What is the advantage of using Formal Specification?",
      "It <b>reduces requirements errors</b>, because it forces a detailed analysis of the requirements: incompleteness and inconsistencies are discovered and resolved early, which <b>reduces rework</b> and its cost.",
      "Slide 5: \"This reduces requirements errors as it forces a detailed analysis of the requirements. Incompleteness and inconsistencies can be discovered and resolved.\" Slide 4: the principal benefit of formal methods is reducing the number of errors in systems, mainly critical systems.",
      S, "Q5.1", 5)
short("F26b-5-2", 10, 5, "Servicing vs phase-out",
      "When the software is at the Servicing or Phase-out stage of its life cycle, it is still used. So, what is the difference between the Servicing and Phase-out stages?",
      "<b>Servicing:</b> changes are still made, but only those needed to keep it operational (bug fixes and environment changes); no new functionality is added.<br><b>Phase-out:</b> the software may still be used, but <b>no further changes</b> are made to it.",
      "Slide 5 (Evolution and servicing) defines both stages.",
      S, "Q5.2", 5)
short("F26b-5-3", 10, "6, 16, 19, 25", "Evolution, maintenance, re-engineering, refactoring",
      "Each statement below corresponds to one of the given options. Select the correct answer.<br><b>Options:</b> Evolution · Maintenance · Re-engineering · Re-factoring"
      + ol(["Its cost is greater than development costs (2* to 100*)", "Derived by proposals for change", "Make the system easier to maintain", "You can think of it as preventive maintenance"]),
      ol(["<b>Maintenance</b>", "<b>Evolution</b>", "<b>Re-engineering</b>", "<b>Re-factoring</b>"]),
      "Slide 16: maintenance costs are \"usually greater than development costs (2* to 100* depending on the application)\". Slide 6: \"Proposals for change are the driver for system evolution.\" "
      "Slide 19: \"Re-engineering involves adding effort to make them easier to maintain.\" Slide 25: \"You can think of refactoring as 'preventative maintenance'\".",
      S, "Q5.3", 5)
