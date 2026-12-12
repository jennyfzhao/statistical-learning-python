# BF550 · statsmodels tutorial

One notebook, `statsmodels-tutorial.ipynb`, for the lab time of unit 9 (Fri Nov 6 · Mon Nov 9 ·
Wed Nov 11). It shows how to describe a linear model with a formula such as `"expr ~ dose"` or
`"expr ~ genotype * dose"`, fit it with statsmodels, and read the fitted numbers, their p-values
and R². The unit 9 lectures fit every model this way. You work through it during lab time, with
instructors and TAs in the room. Nothing here is submitted and nothing here is graded.

## Before you open it

statsmodels is not yet in the `bf550` environment. Install it once, from a terminal where your
environment lives:

```bash
conda install -n bf550 -c conda-forge statsmodels
```

Then open the notebook in VS Code and pick the `bf550` kernel, the environment your problem
sets ship. There is no second environment.

## Self-checks

The notebook carries its own self-checks. They report and never grade: ⬜ not attempted, ❌ not
passing yet with a hint, ✅ passing. Run a check as often as you like. It only reads your work.

## Break it

This notebook is for changing. Move a line, predict what happens, run it, find out whether you
were right. Every cell is editable on purpose. If you wreck one beyond repair,
`git checkout statsmodels-tutorial.ipynb` puts it back the way it shipped. Commit and push
whenever you like; this repository is yours.

Everything else about the course, including the schedule and the textbook, is at
[bu-cds-bf550.github.io](https://bu-cds-bf550.github.io).
