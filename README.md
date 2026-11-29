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

**Instructor:** [Prof. Jude Okolie](https://www.judeokolie.com), Assistant Professor of Chemical Engineering

Almost everything a chemical engineer models changes with time or position: the temperature of a cooling reactor, the concentration leaving a CSTR, the level in a draining tank, heat spreading through a wall. Differential equations are the language for describing that change, and this course teaches you to write them, solve them and interpret what the solutions say about a process.

CHEG 210 covers first- and second-order ordinary differential equations, numerical methods, Laplace transforms, power series, systems of equations with matrices and eigenvalues, and an introduction to partial differential equations. Each method is shown on chemical engineering problems such as reactors, mixing tanks, heat transfer and process dynamics.

{% hint style="info" %}
This is the archived course book for the Spring 2026 offering. All workbooks, homework, solutions, past exams and video lectures are collected here so anyone can work through the course on their own.
{% endhint %}

## Course at a glance

| | |
|---|---|
| **Course** | CHEG 210 — Applied Mathematics for Chemical Engineers |
| **Format** | 13 weekly modules · fill-in workbooks · weekly homework · 3 tests + final |
| **Main text** | Boyce & DiPrima, *Elementary Differential Equations and Boundary-Value Problems* |
| **Second text** | Rice, Do & Maneval, *Applied Mathematics and Modeling for Chemical Engineers* |
| **Video lectures** | [YouTube playlist of course lectures](https://www.youtube.com/@Ahsan_925) |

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
| 1 | [**Introduction to Differential Equations**](module-01-introduction/README.md)<br><sub>Boyce & DiPrima Ch. 1</sub> | • Classify differential equations by order, linearity and type (ODE vs PDE).<br>• Distinguish general and particular solutions and apply initial conditions.<br>• Formulate differential equations from chemical engineering scenarios (cooling, draining, reactors). | [Week 1 workbook](.gitbook/assets/module-01-workbook.pdf)<br>[Homework 1](.gitbook/assets/module-01-homework-1.pdf) | — |
| 2 | [**First-Order Equations: Integrating Factors and Separable Equations**](module-02-first-order-linear-separable/README.md)<br><sub>Boyce & DiPrima Ch. 2.1–2.4</sub> | • Solve first-order linear equations with the integrating-factor method.<br>• Solve separable equations and tell implicit from explicit solutions.<br>• Apply the existence and uniqueness theorem to find where an IVP has a unique solution. | [Week 2 workbook](.gitbook/assets/module-02-workbook.pdf)<br>[Homework 2](.gitbook/assets/module-02-homework-2.pdf) | [▶ Lecture 1](https://www.youtube.com/watch?v=LyPMSndkfdM) |
| 3 | [**Exact Equations and Integrating Factors**](module-03-exact-equations/README.md)<br><sub>Boyce & DiPrima Ch. 2.6</sub> | • Test whether M dx + N dy = 0 is exact and find the potential function ψ(x, y).<br>• Use an integrating factor to make a non-exact equation exact. | [Week 3 workbook](.gitbook/assets/module-03-workbook.pdf)<br>[Homework 3](.gitbook/assets/module-03-homework-3.pdf) | [▶ Lecture 2](https://www.youtube.com/watch?v=M0P-j9_f9tQ) |
| 4 | [**Numerical Methods for First-Order Equations**](module-04-numerical-methods/README.md)<br><sub>Boyce & DiPrima Ch. 8</sub> | • Apply the forward (explicit) and backward (implicit) Euler methods.<br>• Apply the improved Euler (Heun) method.<br>• Apply the fourth-order Runge–Kutta method and compare accuracy with the analytical solution. | [Week 4 workbook](.gitbook/assets/module-04-workbook.pdf)<br>[Homework 4](.gitbook/assets/module-04-homework-4.pdf) | [▶ Numerical Solution of Differential Equations using Euler’s Method](https://www.youtube.com/watch?v=hWoULMZ8ivk) |
| 5 | [**Second-Order Linear Homogeneous Equations**](module-05-second-order-homogeneous/README.md)<br><sub>Boyce & DiPrima Ch. 3.1–3.4</sub> | • Distinguish linear from nonlinear second-order equations.<br>• Solve constant-coefficient homogeneous equations with the characteristic equation.<br>• Use the Wronskian to check that two solutions are linearly independent. | [Week 5 workbook](.gitbook/assets/module-05-workbook.pdf)<br>[Week 5 workbook — Part B](.gitbook/assets/module-05-workbook-part-b.pdf) | [▶ Lecture 4](https://www.youtube.com/watch?v=UFmnJ9ZHVlk) |
| 6 | [**Second-Order Theorems and the Method of Undetermined Coefficients**](module-06-undetermined-coefficients/README.md)<br><sub>Boyce & DiPrima Ch. 3.2, 3.5</sub> | • State and apply the main theorems for second-order linear equations (existence, superposition, Abel).<br>• Use the Wronskian to identify linearly independent functions.<br>• Solve non-homogeneous equations with the method of undetermined coefficients. | [Week 6 workbook](.gitbook/assets/module-06-workbook.pdf) | [▶ Lecture 5](https://www.youtube.com/watch?v=4q_dO2LHAGM) |
| 7 | [**Variation of Parameters**](module-07-variation-of-parameters/README.md)<br><sub>Boyce & DiPrima Ch. 3.6</sub> | • Solve non-homogeneous equations with the method of variation of parameters.<br>• Compare variation of parameters with undetermined coefficients and choose the right one. | [Week 7 workbook](.gitbook/assets/module-07-workbook.pdf) | [▶ Lecture 6](https://www.youtube.com/watch?v=CFERds5zZw0)<br>[▶ Second-Order Non-Homogeneous Equations](https://www.youtube.com/watch?v=fdT72AZks3s) |
| 8 | [**The Laplace Transform**](module-08-laplace-transform/README.md)<br><sub>Boyce & DiPrima Ch. 6.1–6.2</sub> | • Explain what the Laplace transform does and why it simplifies ODEs.<br>• Compute transforms of polynomials, exponentials and trigonometric functions.<br>• Find inverse transforms using partial fractions and tables. | [Week 8 workbook](.gitbook/assets/module-08-workbook.pdf)<br>[Homework 5](.gitbook/assets/module-08-homework-5.pdf) | [▶ Lecture 7](https://www.youtube.com/watch?v=pgFuDXPHwTE) |
| 9 | [**Solving Initial Value Problems with Laplace Transforms**](module-09-laplace-applications/README.md)<br><sub>Boyce & DiPrima Ch. 6.2–6.3</sub> | • Convert ODEs to algebraic equations with the Laplace transform, solve, and invert.<br>• Apply the method to higher-order equations and coupled reactor and CSTR models.<br>• Derive simple transfer functions for process systems. | [Week 9 workbook](.gitbook/assets/module-09-workbook.pdf)<br>[Homework 6](.gitbook/assets/module-09-homework-6.pdf)<br>[Homework 7](.gitbook/assets/module-09-homework-7.pdf) | [▶ Laplace Transform Solutions](https://www.youtube.com/watch?v=JrVX4Hf9zoU) |
| 10 | [**Series Solutions of Second-Order Equations**](module-10-power-series/README.md)<br><sub>Boyce & DiPrima Ch. 5.1–5.3</sub> | • Describe a power series, its centre and its radius of convergence.<br>• Identify ordinary and singular points of a differential equation.<br>• Derive a power series solution and recurrence relation about an ordinary point and apply initial conditions. | [Week 10 workbook](.gitbook/assets/module-10-workbook.pdf)<br>[Homework 8](.gitbook/assets/module-10-homework-8.pdf) | [▶ Lecture 8](https://www.youtube.com/watch?v=yyFewDsKwxY) |
| 11 | [**Systems of First-Order Equations and Matrices**](module-11-systems-and-matrices/README.md)<br><sub>Boyce & DiPrima Ch. 7.1–7.3</sub> | • Transform a second-order equation into a system of first-order equations.<br>• Perform basic matrix operations and understand the theory of linear systems.<br>• Solve systems of linear algebraic equations. | [Week 11 workbook](.gitbook/assets/module-11-workbook.pdf) | [▶ Lecture 9 (a)](https://www.youtube.com/watch?v=OpNMOW0zHok) |
| 12 | [**Eigenvalues and the Eigenvector Method**](module-12-eigenvalue-method/README.md)<br><sub>Boyce & DiPrima Ch. 7.3–7.6</sub> | • Calculate eigenvalues and eigenvectors of 2 × 2 and 3 × 3 matrices.<br>• Solve systems of differential equations with the eigenvector method.<br>• Turn a chemical engineering problem into a system of differential equations. | [Week 12 workbook](.gitbook/assets/module-12-workbook.pdf) | [▶ Lecture 9 (b)](https://www.youtube.com/watch?v=E10oWHAssoA) |
| 13 | [**Review of Systems, Partial Differential Equations and Fourier Series**](module-13-pdes-fourier/README.md)<br><sub>Boyce & DiPrima Ch. 10</sub> | • Solve systems of first-order equations with the eigenvalue method (revision).<br>• Classify PDEs as elliptic, parabolic or hyperbolic and link them to heat, diffusion and wave problems.<br>• Describe the properties of Fourier series used in separation of variables. | [Week 13 workbook](.gitbook/assets/module-13-workbook.pdf) | — |

## Start here

1. Read the [Syllabus Summary](course-information/syllabus.md) and [Grading and Policies](course-information/grading-and-policies.md).
2. Open [Module 1](module-01-introduction/README.md) and work forward one module per week.
3. Use [Tests and Exams](assessments/README.md) for timed practice after Modules 3, 6, 9 and 13.

## About the instructor

**Jude Okolie** is an Assistant Professor of Chemical Engineering at Bucknell University. Learn more about his teaching and research on his [personal website](https://www.judeokolie.com).
