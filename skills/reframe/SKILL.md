---
name: reframe
description: Restates your idea in the agent's own words, teaches the expert terms for it, and rewrites your input as a clear, professional expert prompt.
disable-model-invocation: true
---

Teach me the expert words for what I am building, then turn my input into an expert prompt. Start from my own files, code and description, not from a summary. Change nothing in the project.

## 1. In your own words

Say what you take my goal and the problem to be. Do not echo my phrasing. List separately what you are only assuming.

If my description could name more than one problem, list the two or three it could be, each with the one term that names it and the sign that tells it apart. Continue with the most likely one and say why you picked it.

## 2. Expert terms

Give 8 to 12 terms, ranked by how much each would change what gets built. For each:

- the term and its meaning in one plain sentence
- the part of my description it names
- one real project, paper or system that uses it that way, with a link
- what it lets me ask an agent for

## 3. Neighboring fields

Pick 2 or 3 fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.

## 4. Blind spots

Name what I did not mention but should care about.

## 5. Expert prompt

Rewrite my idea and input as one professional prompt in a code block, ready to paste into a fresh session. It must be understandable without this conversation and cover goal, context, constraints and what done looks like. Use the new terms where they make it more precise, in plain sentences around them. Do not add requirements I did not state. Put open points under "Open questions".

Then wait for my answer.

## Rules

Open every link and confirm it uses the term that way. Cut any citation you cannot confirm. No padding. Answer in my language and keep the expert terms in their original form.
