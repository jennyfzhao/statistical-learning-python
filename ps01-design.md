# Problem Set 1 — Design

Your approach to this unit's problem, before you see ours. **This is graded for being committed
on time, not for being right** — the full grading note is in `ps01.ipynb`, section 2.

## The problem

> **Problem 1.**
>
> A colleague runs the PTC strip demonstration in a 100-student introductory biology class. Each
> student touches a paper strip treated with phenylthiocarbamide to their tongue and reports
> whether it tastes bitter. **68 report bitter.**
>
> Some things that are true of this setting. PTC perception is largely controlled by one gene,
> *TAS2R38*, and the bitter-tasting allele behaves as dominant — one copy is enough. There are
> three common versions of the gene in circulation, not two, so "the bitter-tasting allele" is
> already a simplification; the two most common versions account for most but not all of the
> variation. Published taster frequencies range from about 55% to about 95% depending on the
> population sampled. Perception is not all-or-nothing: a few people report something faint and
> ambiguous, and four students in this class wrote "maybe" before being asked to pick one. The
> class is not a random sample of anywhere — students chose to take the course, and the roster
> spans many ancestries. The strips came from a single manufacturing lot.
>
> **How common is the bitter-tasting allele in this population, and how sure can you be?**

Write your prose under each heading below. Roughly 400–700 words across the four is about right;
complete sentences, not bullet fragments. The questions under each heading are prompts to write
against — leave them in place, so feedback lands next to what it is about.

**AI level: 2** — think with the agent, look things up, check your vocabulary; the framing, the
decomposition, and the failure analysis are yours. Do not ask it for the approach and write down
what it says: the next unit compares *your* reasoning to ours, and if the design was the agent's
there is nothing to compare. **The one exception is *The checks* below, which is level 1: no AI
at all, even for brainstorming.**

## Frame — what process produced this data?

> What is generating the numbers you are looking at? Tell the story of how one student's answer
> comes to be what it is.
>
> - What is the chain of events between "an allele exists in the population" and "a student
>   writes bitter"?
> - Which of the facts in the problem are you going to **ignore**, and why? Say so explicitly.
>   Deciding what to ignore is most of framing, and a design that silently ignores everything
>   has not framed anything.
> - What is the population you are actually estimating a frequency *for*?

*(your prose here)*

## Decompose — what has to be computed or estimated?

> Break the question into pieces small enough that each one is something you could look up a
> method for.
>
> - List the pieces in order. Number them.
> - Mark any piece you do not know how to do. **Marking it is worth more than papering over it.**
> - Which piece is the actual answer, and which are only in service of it?

*(your prose here)*

## Select — what would the right method need to do?

> You have almost no toolbox yet, and that is fine. **Do not name a method.** Say what a method
> would have to be capable of.
>
> - What does it have to take in, and what does it have to give back?
> - The question asks "how sure can you be" — what would a method have to produce for that part
>   of the question to be answered at all?
> - Is there a second route you can imagine? Name it, and say why you are not taking it.

*(your prose here)*

## Anticipate — how could your answer be wrong, and how would you know?

Every model encodes a necessarily simplified version of the process that produced the data, so
every model is wrong somewhere. This is the hardest of the four, the least taught anywhere, and
the one this course cares about most. It comes in two parts, and every set this term asks both.

### The checks — cases where you already know the answer · **AIAS 1 — no AI**

> Name **at least three** situations where you can say what the answer *must* be before
> computing anything, each with one line on why it has to be that value. At most two may be
> extreme settings — an allele nobody carries, an allele everybody carries. At least one must be
> a relationship between the allele's frequency and the tasters you would see that has to hold
> at *every* frequency in between.
>
> Write them as sentences, not code or formulas-in-code. A check written as a sentence is
> already the name of a test you will write in the next unit, so nothing here is wasted.

*(your checks here)*

### What could still be wrong · AIAS 2

Every check above could pass and your answer could still be wrong.

> - Name at least one failure that none of your checks would catch, and that could only happen
>   to **this** problem. "It might have bugs" is not an answer.
> - If your number came out wrong, what would be the most likely reason?
> - Is there anything in the problem's setting that would push your answer in a *consistent
>   direction* rather than randomly?

*(your prose here)*
