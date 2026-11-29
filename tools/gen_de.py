"""Generate the CHEG 210 GitBook (markdown) and the PDF build plan."""
import json, os, sys

OUT = sys.argv[1]
PROFILE = "https://www.judeokolie.com"
YT = "https://www.youtube.com/watch?v="
CHANNEL = "https://www.youtube.com/@Ahsan_925"
A = ".gitbook/assets"

MODULES = [
    dict(n=1, slug="module-01-introduction", title="Introduction to Differential Equations",
         read="Boyce & DiPrima Ch. 1",
         obj=["Classify differential equations by order, linearity and type (ODE vs PDE).",
              "Distinguish general and particular solutions and apply initial conditions.",
              "Formulate differential equations from chemical engineering scenarios (cooling, draining, reactors)."],
         ideas=["An ODE has one independent variable; a PDE has two or more.",
                "Order = highest derivative; linear means y and its derivatives appear only to the first power, never multiplied together.",
                "A general solution has arbitrary constants; an initial condition fixes them to give a particular solution.",
                "Most ChE models start from a balance: rate in − rate out + generation = accumulation."],
         files=[("wk01.pdf", "Week 1 workbook", "Workbook"), ("wk01_sol.pdf", "Week 1 workbook — solution", "Workbook solution"),
                ("hw01.pdf", "Homework 1", "Homework"), ("hw01_sol.pdf", "Homework 1 — solution", "Homework solution")],
         videos=[]),
    dict(n=2, slug="module-02-first-order-linear-separable", title="First-Order Equations: Integrating Factors and Separable Equations",
         read="Boyce & DiPrima Ch. 2.1–2.4",
         obj=["Solve first-order linear equations with the integrating-factor method.",
              "Solve separable equations and tell implicit from explicit solutions.",
              "Apply the existence and uniqueness theorem to find where an IVP has a unique solution."],
         ideas=["For y′ + p(t)y = g(t), multiply by μ(t) = exp(∫p dt) so the left side becomes (μy)′.",
                "Separable: write as N(y)dy = M(x)dx and integrate both sides.",
                "A unique solution exists on any interval containing t₀ where p and g are continuous."],
         files=[("wk02.pdf", "Week 2 workbook", "Workbook"), ("wk02_sol.pdf", "Week 2 workbook — solution", "Workbook solution"),
                ("hw02.pdf", "Homework 2", "Homework"), ("hw02_sol.pdf", "Homework 2 — solution", "Homework solution")],
         videos=[("LyPMSndkfdM", "Lecture 1 — Integrating Factor Method")]),
    dict(n=3, slug="module-03-exact-equations", title="Exact Equations and Integrating Factors",
         read="Boyce & DiPrima Ch. 2.6",
         obj=["Test whether M dx + N dy = 0 is exact and find the potential function ψ(x, y).",
              "Use an integrating factor to make a non-exact equation exact."],
         ideas=["Exact when ∂M/∂y = ∂N/∂x; the solution is ψ(x, y) = C with ψₓ = M and ψᵧ = N.",
                "If (Mᵧ − Nₓ)/N depends on x only, μ(x) = exp(∫(Mᵧ − Nₓ)/N dx) makes the equation exact."],
         files=[("wk03.pdf", "Week 3 workbook", "Workbook"), ("wk03_sol.pdf", "Week 3 workbook — solution", "Workbook solution"),
                ("notes_exact.pdf", "Additional notes on exact equations", "Notes"),
                ("hw03.pdf", "Homework 3", "Homework"), ("hw03_sol.pdf", "Homework 3 — solution", "Homework solution")],
         videos=[("M0P-j9_f9tQ", "Lecture 2 — Exact Differential Equations")]),
    dict(n=4, slug="module-04-numerical-methods", title="Numerical Methods for First-Order Equations",
         read="Boyce & DiPrima Ch. 8",
         obj=["Apply the forward (explicit) and backward (implicit) Euler methods.",
              "Apply the improved Euler (Heun) method.",
              "Apply the fourth-order Runge–Kutta method and compare accuracy with the analytical solution."],
         ideas=["Euler: yₙ₊₁ = yₙ + h f(tₙ, yₙ) — first-order accurate.",
                "Backward Euler evaluates f at the new point, so it is implicit but more stable.",
                "Heun averages the slopes at both ends of the step (second order); RK4 uses four slopes (fourth order).",
                "Halving h cuts the Euler error roughly in half and the RK4 error by about 16×."],
         files=[("wk04.pdf", "Week 4 workbook", "Workbook"), ("hw04.pdf", "Homework 4", "Homework")],
         videos=[("hWoULMZ8ivk", "Numerical Solution of Differential Equations using Euler’s Method")]),
    dict(n=5, slug="module-05-second-order-homogeneous", title="Second-Order Linear Homogeneous Equations",
         read="Boyce & DiPrima Ch. 3.1–3.4",
         obj=["Distinguish linear from nonlinear second-order equations.",
              "Solve constant-coefficient homogeneous equations with the characteristic equation.",
              "Use the Wronskian to check that two solutions are linearly independent."],
         ideas=["Try y = e^{rt}: ar² + br + c = 0.",
                "Distinct real roots → c₁e^{r₁t} + c₂e^{r₂t}; repeated root → (c₁ + c₂t)e^{rt}; complex λ ± iμ → e^{λt}(c₁cos μt + c₂sin μt).",
                "Two solutions form a fundamental set when W(y₁, y₂) = y₁y₂′ − y₁′y₂ ≠ 0."],
         files=[("wk05.pdf", "Week 5 workbook", "Workbook"), ("wk05b.pdf", "Week 5 workbook — Part B", "Workbook")],
         videos=[("UFmnJ9ZHVlk", "Lecture 4 — Second-Order Differential Equations")]),
    dict(n=6, slug="module-06-undetermined-coefficients", title="Second-Order Theorems and the Method of Undetermined Coefficients",
         read="Boyce & DiPrima Ch. 3.2, 3.5",
         obj=["State and apply the main theorems for second-order linear equations (existence, superposition, Abel).",
              "Use the Wronskian to identify linearly independent functions.",
              "Solve non-homogeneous equations with the method of undetermined coefficients."],
         ideas=["General solution = complementary solution y_c + one particular solution Y.",
                "Guess Y with the same form as g(t); multiply by t (or t²) if the guess already solves the homogeneous equation.",
                "Abel’s theorem: W(t) = c·exp(−∫p dt), so W is either never zero or always zero."],
         files=[("wk06_updated.pdf", "Week 6 workbook", "Workbook")],
         videos=[("4q_dO2LHAGM", "Lecture 5 — Non-Homogeneous Equations and Undetermined Coefficients")]),
    dict(n=7, slug="module-07-variation-of-parameters", title="Variation of Parameters",
         read="Boyce & DiPrima Ch. 3.6",
         obj=["Solve non-homogeneous equations with the method of variation of parameters.",
              "Compare variation of parameters with undetermined coefficients and choose the right one."],
         ideas=["Y = −y₁∫(y₂g/W)dt + y₂∫(y₁g/W)dt works for any continuous g(t).",
                "Undetermined coefficients is faster but only works for polynomial, exponential, sine/cosine forcing."],
         files=[("wk07.pdf", "Week 7 workbook", "Workbook"), ("wk07_sol.pdf", "Week 7 workbook — solution", "Workbook solution")],
         videos=[("CFERds5zZw0", "Lecture 6 — Second-Order Non-Homogeneous Linear Equations"),
                 ("fdT72AZks3s", "Second-Order Non-Homogeneous Equations — Part 2")]),
    dict(n=8, slug="module-08-laplace-transform", title="The Laplace Transform",
         read="Boyce & DiPrima Ch. 6.1–6.2",
         obj=["Explain what the Laplace transform does and why it simplifies ODEs.",
              "Compute transforms of polynomials, exponentials and trigonometric functions.",
              "Find inverse transforms using partial fractions and tables."],
         ideas=["ℒ{f(t)} = F(s) = ∫₀^∞ e^{−st} f(t) dt.",
                "ℒ{y′} = sY − y(0); ℒ{y″} = s²Y − sy(0) − y′(0): derivatives become algebra.",
                "Complete the square for complex roots; use partial fractions for real roots."],
         files=[("wk08.pdf", "Week 8 workbook", "Workbook"), ("wk08_sol.pdf", "Week 8 workbook — solution", "Workbook solution"),
                ("laplace_table.pdf", "Table of Laplace transforms", "Reference"),
                ("notes_laplace.pdf", "Additional Laplace transform notes", "Notes"),
                ("hw05.pdf", "Homework 5", "Homework")],
         videos=[("pgFuDXPHwTE", "Lecture 7 — Laplace Transform")]),
    dict(n=9, slug="module-09-laplace-applications", title="Solving Initial Value Problems with Laplace Transforms",
         read="Boyce & DiPrima Ch. 6.2–6.3",
         obj=["Convert ODEs to algebraic equations with the Laplace transform, solve, and invert.",
              "Apply the method to higher-order equations and coupled reactor and CSTR models.",
              "Derive simple transfer functions for process systems."],
         ideas=["Transform → solve for Y(s) → partial fractions → invert.",
                "Initial conditions enter automatically, so there are no constants to find at the end.",
                "A transfer function G(s) = output/input (zero initial conditions) is the starting point for process control."],
         files=[("wk09.pdf", "Week 9 workbook", "Workbook"), ("wk09_sol.pdf", "Week 9 workbook — solution", "Workbook solution"),
                ("hw06.pdf", "Homework 6", "Homework"), ("hw06_sol.pdf", "Homework 6 — solution", "Homework solution"),
                ("hw07.pdf", "Homework 7", "Homework"), ("hw07_sol.pdf", "Homework 7 — solution", "Homework solution")],
         videos=[("JrVX4Hf9zoU", "Laplace Transform Solutions — Part B")]),
    dict(n=10, slug="module-10-power-series", title="Series Solutions of Second-Order Equations",
         read="Boyce & DiPrima Ch. 5.1–5.3",
         obj=["Describe a power series, its centre and its radius of convergence.",
              "Identify ordinary and singular points of a differential equation.",
              "Derive a power series solution and recurrence relation about an ordinary point and apply initial conditions."],
         ideas=["Assume y = Σ aₙ(x − x₀)ⁿ, substitute, shift indices and match powers to get a recurrence relation.",
                "x₀ is an ordinary point when P(x₀) ≠ 0 in P y″ + Q y′ + R y = 0.",
                "The series converges at least as far as the nearest singular point (real or complex)."],
         files=[("wk10.pdf", "Week 10 workbook", "Workbook"), ("wk10_sol.pdf", "Week 10 workbook — solution", "Workbook solution"),
                ("wk10_extra.pdf", "Week 10 additional practice questions", "Practice"),
                ("hw08.pdf", "Homework 8", "Homework")],
         videos=[("yyFewDsKwxY", "Lecture 8 — Power Series")]),
    dict(n=11, slug="module-11-systems-and-matrices", title="Systems of First-Order Equations and Matrices",
         read="Boyce & DiPrima Ch. 7.1–7.3",
         obj=["Transform a second-order equation into a system of first-order equations.",
              "Perform basic matrix operations and understand the theory of linear systems.",
              "Solve systems of linear algebraic equations."],
         ideas=["Set x₁ = y, x₂ = y′ to turn y″ + py′ + qy = 0 into x′ = A x.",
                "A x = b has a unique solution when det A ≠ 0.",
                "Row reduction (Gaussian elimination) is the workhorse for algebraic systems."],
         files=[("wk11.pdf", "Week 11 workbook", "Workbook")],
         videos=[("OpNMOW0zHok", "Lecture 9 (a) — Matrices")]),
    dict(n=12, slug="module-12-eigenvalue-method", title="Eigenvalues and the Eigenvector Method",
         read="Boyce & DiPrima Ch. 7.3–7.6",
         obj=["Calculate eigenvalues and eigenvectors of 2 × 2 and 3 × 3 matrices.",
              "Solve systems of differential equations with the eigenvector method.",
              "Turn a chemical engineering problem into a system of differential equations."],
         ideas=["Eigenvalues solve det(A − λI) = 0; each gives a solution x = ξ e^{λt}.",
                "General solution x = c₁ξ₁e^{λ₁t} + c₂ξ₂e^{λ₂t} for distinct eigenvalues.",
                "Signs of the eigenvalues tell you stability: all negative real parts → the system settles."],
         files=[("wk12.pdf", "Week 12 workbook", "Workbook")],
         videos=[("E10oWHAssoA", "Lecture 9 (b) — Eigenvalues and Eigenvectors")]),
    dict(n=13, slug="module-13-pdes-fourier", title="Review of Systems, Partial Differential Equations and Fourier Series",
         read="Boyce & DiPrima Ch. 10",
         obj=["Solve systems of first-order equations with the eigenvalue method (revision).",
              "Classify PDEs as elliptic, parabolic or hyperbolic and link them to heat, diffusion and wave problems.",
              "Describe the properties of Fourier series used in separation of variables."],
         ideas=["Elliptic (Laplace) = steady state; parabolic (heat/diffusion) = transient spreading; hyperbolic (wave) = propagation.",
                "Separation of variables u = X(x)T(t) turns a linear PDE into ODEs.",
                "Fourier series represent the initial condition as a sum of sines and cosines that fit the boundary conditions."],
         files=[("wk13.pdf", "Week 13 workbook", "Workbook")],
         videos=[]),
]

EXAMS = [("practice_test.pdf", "exam-practice-questions", "Practice questions (before Test 2)", "Practice", "Week 5"),
         ("test1.pdf", "exam-test-1", "Test 1", "Past exam", "Week 3 · Modules 1–3"),
         ("test2.pdf", "exam-test-2", "Test 2", "Past exam", "Week 6 · Modules 4–6"),
         ("test2_sol.pdf", "exam-test-2-solution", "Test 2 — solution", "Solution", "Week 6"),
         ("test3.pdf", "exam-test-3", "Test 3 (take-home, computational)", "Past exam", "Week 9 · Modules 7–9"),
         ("exam_practice_partB.pdf", "exam-final-practice-part-b", "Final exam practice — Part B", "Practice", "Final exam"),
         ("final_partA.pdf", "exam-final-part-a", "Final examination — Part A", "Past exam", "All modules"),
         ("final_partB.pdf", "exam-final-part-b", "Final examination — Part B", "Past exam", "All modules")]

KIND_SLUG = {"Workbook": "workbook", "Workbook solution": "workbook-solution", "Notes": "notes",
             "Homework": "homework", "Homework solution": "homework-solution", "Reference": "reference", "Practice": "practice"}

plan = []
def outname(m, src, label, kind):
    base = os.path.splitext(src)[0]
    tag = {"wk05b": "workbook-part-b", "notes_exact": "notes-exact-equations", "notes_laplace": "notes-laplace",
           "laplace_table": "laplace-table", "wk10_extra": "practice"}.get(base)
    if base.startswith("hw"):
        tag = f"homework-{int(base[2:4])}" + ("-solution" if base.endswith("sol") else "")
    if not tag:
        tag = KIND_SLUG[kind]
    return f"module-{m['n']:02d}-{tag}.pdf"

for m in MODULES:
    m["out"] = []
    for src, label, kind in m["files"]:
        o = outname(m, src, label, kind)
        plan.append(dict(src=src, out=o, title=label, kind=kind, module=f"Module {m['n']}: {m['title']}"))
        m["out"].append((o, label, kind))
for src, slug, label, kind, when in EXAMS:
    plan.append(dict(src=src, out=f"{slug}.pdf", title=label, kind=kind, module=when))
plan.append(dict(src="syllabus.pdf", out="syllabus.pdf", title="Course syllabus", kind="Syllabus", module="Spring 2026"))
json.dump(plan, open(os.path.join(OUT, "..", "plan.json"), "w"), indent=1)

os.makedirs(OUT, exist_ok=True)
def w(path, text):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(text.strip() + "\n")

def link(o, label, up=True):
    return f"[{label}]({'../' if up else ''}{A}/{o})"

# ---- module pages
for m in MODULES:
    L = [f"# Module {m['n']}: {m['title']}\n",
         f"> **Week {m['n']}** · **Reading:** {m['read']}\n"]
    L.append("## Learning objectives\n\nBy the end of this module you should be able to:\n")
    L += [f"{i}. {o}" for i, o in enumerate(m["obj"], 1)]
    if m["videos"]:
        L.append("\n## Video lectures\n")
        for vid, t in m["videos"]:
            L.append(f"{{% embed url=\"{YT}{vid}\" %}}\n{t}\n{{% endembed %}}\n")
    L.append("\n## Course materials\n")
    for o, label, kind in m["out"]:
        L.append(f'{{% file src="../{A}/{o}" %}}\n{label}\n{{% endfile %}}\n')
    if m["n"] in (4, 5, 6, 11, 12, 13):
        L.append("*No written solution was issued for this week's workbook. Work through it alongside the video lecture (where available) and the textbook.*\n")
    L.append("## Key ideas\n")
    L += [f"- {i}" for i in m["ideas"]]
    L.append("\n## How to study this module\n")
    L.append("1. Read the textbook sections listed above.")
    if m["videos"]:
        L.append("2. Watch the video lecture and pause to try each example before the solution is shown.")
    else:
        L.append("2. Skim the workbook so you know which questions are coming.")
    L.append("3. Fill in the workbook — attempt every question before you look at any solution.")
    L.append("4. Do the homework (if listed) and check it against the solution.")
    w(f"{m['slug']}/README.md", "\n".join(L))

# ---- exams page
L = ["# Tests and Exams\n",
     "Past assessments from the Spring 2026 offering. Use them as timed practice: set a clock, close your notes (except the formula sheet each test allows) and only then check the solution.\n",
     "| Assessment | When / coverage | Weight |", "|---|---|---|",
     "| Test 1 | Week 3 · Modules 1–3 | 10% |", "| Test 2 | Week 6 · Modules 4–6 | 10% |",
     "| Test 3 | Week 9 · Modules 7–9 | 10% |", "| Final exam (Parts A and B) | All modules | 30% |\n"]
for title, keys in [("Tests", ["practice_test.pdf", "test1.pdf", "test2.pdf", "test2_sol.pdf", "test3.pdf"]),
                    ("Final examination", ["exam_practice_partB.pdf", "final_partA.pdf", "final_partB.pdf"])]:
    L.append(f"## {title}\n")
    for src, slug, label, kind, when in EXAMS:
        if src in keys:
            L.append(f'{{% file src="../{A}/{slug}.pdf" %}}\n{label} — {when}\n{{% endfile %}}\n')
L.append("*Only Test 2 has a published solution. For the others, check your answers against the workbook solutions and the textbook.*")
w("assessments/README.md", "\n".join(L))

# ---- course info
w("course-information/syllabus.md", f"""
# Syllabus Summary

**CHEG 210 — Applied Mathematics for Chemical Engineering** · Spring 2026 · Bucknell University

**Instructor:** [Prof. Jude Okolie]({PROFILE}) · **Teaching assistants:** Reed Muir, Ahsan Khan

**Lecture:** Tuesday/Thursday 8:30–9:50 AM · **Lab:** Wednesday afternoons

{{% file src="../{A}/syllabus.pdf" %}}
Full course syllabus (PDF)
{{% endfile %}}

## Textbooks

1. W. E. Boyce and R. C. DiPrima, *Elementary Differential Equations and Boundary-Value Problems*, 9th ed., Wiley (2009). **Book 1.**
2. R. G. Rice, D. D. Do and J. E. Maneval, *Applied Mathematics and Modeling for Chemical Engineers*. **Book 2.**

## Course description

The course introduces the applied mathematics chemical engineers use to model and analyse processes: ordinary and partial differential equations, Laplace transforms and matrices, solved both analytically and with the computer. Examples come from reactor modelling, heat exchangers and separations, process control and transport phenomena.

## Topics and reading (Book 1)

| Topic | Chapter | Modules |
|---|---|---|
| Introduction to differential equations | 1 | 1 |
| First-order differential equations | 2 | 2–3 |
| Numerical methods | 8 | 4 |
| Second-order linear equations | 3 | 5–7 |
| The Laplace transform | 6 | 8–9 |
| Series solutions of second-order linear equations | 5 | 10 |
| Systems of first-order linear equations | 7 | 11–12 |
| Partial differential equations | 10 | 13 |
| Differential equations in Python | — | Labs and Test 3 |
""")
w("course-information/grading-and-policies.md", """
# Grading and Policies

## Course grade

| Component | Weight |
|---|---|
| In-class participation | 10% |
| Test 1 (Week 3) | 10% |
| Test 2 (Week 6) | 10% |
| Test 3 (Week 9) | 10% |
| Final exam | 30% |
| Homework | 10% |
| Labs and JQUIZZ | 20% |

**Approximate grade ranges:** A 90–100 · B 80–89 · C 70–79 · D 60–69

## Homework

- Homework was handed out weekly and due one week later, before class, on paper.
- Late homework was not accepted.
- Solutions were posted after the due date. In this book they sit on the module pages next to each homework.

## Labs

Ten labs covered the course topics, starting in Week 3, with reports submitted by email. Lab manuals are not part of this book.

## The workbook approach

There are no separate lecture notes. Each week has a **fill-in workbook** with that week's learning objectives and the in-class problems. Bring it to class, complete it during the session and finish it afterwards. The completed workbook becomes your study guide for the tests.
""")

# ---- README
rows = []
for m in MODULES:
    mats = "<br>".join(f"[{l}](.gitbook/assets/{o})" for o, l, k in m["out"] if k in ("Workbook", "Homework"))
    vids = "<br>".join(f"[▶ {t.split(' — ')[0]}]({YT}{v})" for v, t in m["videos"]) or "—"
    obj = "<br>".join("• " + o for o in m["obj"])
    rows.append(f"| {m['n']} | [**{m['title']}**]({m['slug']}/README.md)<br><sub>{m['read']}</sub> | {obj} | {mats} | {vids} |")

w("README.md", f"""
---
cover: .gitbook/assets/cover.png
coverY: 0
layout:
  cover:
    visible: true
    size: hero
---

# Welcome

**Spring 2026 · Bucknell University · Department of Chemical Engineering**

**Instructor:** [Prof. Jude Okolie]({PROFILE}), Assistant Professor of Chemical Engineering

Almost everything a chemical engineer models changes with time or position: the temperature of a cooling reactor, the concentration leaving a CSTR, the level in a draining tank, heat spreading through a wall. Differential equations are the language for describing that change, and this course teaches you to write them, solve them and interpret what the solutions say about a process.

CHEG 210 covers first- and second-order ordinary differential equations, numerical methods, Laplace transforms, power series, systems of equations with matrices and eigenvalues, and an introduction to partial differential equations. Each method is shown on chemical engineering problems such as reactors, mixing tanks, heat transfer and process dynamics.

{{% hint style="info" %}}
This is the archived course book for the Spring 2026 offering. All workbooks, homework, solutions, past exams and video lectures are collected here so anyone can work through the course on their own.
{{% endhint %}}

## Course at a glance

| | |
|---|---|
| **Course** | CHEG 210 — Applied Mathematics for Chemical Engineers |
| **Format** | 13 weekly modules · fill-in workbooks · weekly homework · 3 tests + final |
| **Main text** | Boyce & DiPrima, *Elementary Differential Equations and Boundary-Value Problems* |
| **Second text** | Rice, Do & Maneval, *Applied Mathematics and Modeling for Chemical Engineers* |
| **Video lectures** | [YouTube playlist of course lectures]({CHANNEL}) |

## What you will be able to do

- **Model:** turn a physical description (balance, rate law, Newton's law of cooling) into a differential equation with the right initial or boundary conditions.
- **Solve analytically:** integrating factors, separation, exact equations, characteristic equations, undetermined coefficients, variation of parameters, Laplace transforms, power series and eigenvectors.
- **Solve numerically:** Euler, backward Euler, Heun and Runge–Kutta, and judge accuracy and stability.
- **Interpret:** read long-time behaviour, stability and physical meaning from a solution.

## How each module works

1. **Learning objectives:** what you should be able to do by the end of the week.
2. **Video lecture:** a recorded lecture on the topic (most modules).
3. **Workbook:** the in-class problems, with a worked solution where one was issued.
4. **Homework:** practice problems with solutions where available.
5. **Key ideas:** a short summary to review before tests.

## Modules

| # | Module | Learning objectives | Materials | Video |
|---|---|---|---|---|
{chr(10).join(rows)}

## Start here

1. Read the [Syllabus Summary](course-information/syllabus.md) and [Grading and Policies](course-information/grading-and-policies.md).
2. Open [Module 1](module-01-introduction/README.md) and work forward one module per week.
3. Use [Tests and Exams](assessments/README.md) for timed practice after Modules 3, 6, 9 and 13.

## About the instructor

**Jude Okolie** is an Assistant Professor of Chemical Engineering at Bucknell University. Learn more about his teaching and research on his [personal website]({PROFILE}).
""")

summ = ["# Table of contents\n", "* [Welcome](README.md)\n", "## Course Information\n",
        "* [Syllabus Summary](course-information/syllabus.md)", "* [Grading and Policies](course-information/grading-and-policies.md)\n",
        "## Modules\n"]
summ += [f"* [Module {m['n']}: {m['title']}]({m['slug']}/README.md)" for m in MODULES]
summ += ["\n## Assessments\n", "* [Tests and Exams](assessments/README.md)"]
w("SUMMARY.md", "\n".join(summ))
w(".gitbook.yaml", "root: ./\n\nstructure:\n  readme: README.md\n  summary: SUMMARY.md")
w("gitbook-docs.yaml", """
$schema: https://api.gitbook.com/gitbook-docs.yaml
site:
  title: "CHEG 210: Applied Mathematics for Chemical Engineers"
  structure:
    - type: space
      key: space-cheg210-course-book
      title: CHEG 210 Course Book
      path: course
      default: true
      content:
        directory: ./
""")
print("modules", len(MODULES), "pdfs", len(plan))
