# Module 4: Numerical Methods for First-Order Equations

> **Week 4** · **Reading:** Boyce & DiPrima Ch. 8

## Learning objectives

By the end of this module you should be able to:

1. Apply the forward (explicit) and backward (implicit) Euler methods.
2. Apply the improved Euler (Heun) method.
3. Apply the fourth-order Runge–Kutta method and compare accuracy with the analytical solution.

## Video lectures

{% embed url="https://www.youtube.com/watch?v=hWoULMZ8ivk" %}
Numerical Solution of Differential Equations using Euler’s Method
{% endembed %}


## Course materials

{% file src="../.gitbook/assets/module-04-workbook.pdf" %}
Week 4 workbook
{% endfile %}

{% file src="../.gitbook/assets/module-04-homework-4.pdf" %}
Homework 4
{% endfile %}

*No written solution was issued for this week's workbook. Work through it alongside the video lecture (where available) and the textbook.*

## Key ideas

- Euler: yₙ₊₁ = yₙ + h f(tₙ, yₙ) — first-order accurate.
- Backward Euler evaluates f at the new point, so it is implicit but more stable.
- Heun averages the slopes at both ends of the step (second order); RK4 uses four slopes (fourth order).
- Halving h cuts the Euler error roughly in half and the RK4 error by about 16×.

## How to study this module

1. Read the textbook sections listed above.
2. Watch the video lecture and pause to try each example before the solution is shown.
3. Fill in the workbook — attempt every question before you look at any solution.
4. Do the homework (if listed) and check it against the solution.
