# Latinviva Skills


Practise Latin in your own AI tool through short conversations, grammar explanations and vocabulary review.


**[Try the reading room in your browser →](https://paysondong.github.io/latin.html)** · [See the grammar lesson](skills/latin-grammar/references/analysis-guide.md) · [Check the exercises](#local-validation)

## Does *puellae* always mean “girls”?

A librarian holds out a book and says *Puellae librum do.* Who gets it?

<details>
<summary>Try a clue</summary>

The verb *do* means “I give”. The word *librum* tells us what changes hands. Imagine one girl waiting at the desk.

</details>

<details>
<summary>Check the reading</summary>

“I give a book to the girl.” In this scene *puellae* is the recipient, a dative singular. Change the scene to a group reading together and the same spelling appears in *Puellae libros legunt*, “The girls are reading books.” Now *puellae* is the plural subject.

The first sentence can also mean “I give the girl’s book” in a different context. A good practice partner should ask what the speaker means before marking an answer wrong.

</details>

The browser exercise uses fixed, authored examples. It runs without a model or an account. The three skills below are separate teaching instructions for an AI tool. The website, App and business backend have separate source code.


**Status: all three skills are drafts. There are no formal releases yet; compatibility with host tools and teaching behaviour still need validation.**


## Latin could use a few more people to talk to

I'm Payson, a tenth-grade student, and I started learning Latin in seventh grade. I soon discovered that finding someone to practice with was a little harder than finding someone who wanted to talk about literally anything else.

I got involved in a Latin-learning app because I wanted to explore ways to make learning the language more accessible. Later, as AI tools developed and I started seeing reusable skills, I had another idea: what if you could bring Latin practice into an AI tool you already use?

That is the idea behind Latinviva Skills. A short conversation, help untangling a sentence, or a few vocabulary questions should be easy to start whenever curiosity strikes. Even if that curiosity is, “Wait, why does this word have so many endings?”

## What I'm trying to make

I want Latin practice to feel like something you can jump into, make mistakes in, and come back to. There is room for serious grammar and slightly ridiculous conversations in the same project.

This repository focuses on three small skills: conversation, grammar, and vocabulary. Each one gives an AI tool instructions and reference material for a particular kind of practice. My earlier involvement in a Latin-learning app helped inspire the idea; this repository contains the skills rather than that app's source code.

I use AI tools to help develop this project, and the materials include AI-assisted work. I'm still a learner myself. I want to keep improving the examples and checking whether the feedback is accurate and useful. An answer that sounds confident still needs to be right, especially when someone is trying to learn from it.

The skills are still drafts. My next step is to try them in real practice sessions, check the explanations, and revise the parts that are confusing. The technical notes below explain what is included and what still needs testing.

## Skills


| Skill | Purpose | Entry point |
| --- | --- | --- |
| latin-conversation | Practise short dialogues with optional hints and focused corrections | [Skill instructions](skills/latin-conversation/SKILL.md) |
| latin-grammar | Understand forms, syntax and translations; explore ambiguity and practise a specific point | [Skill instructions](skills/latin-grammar/SKILL.md) |
| latin-vocabulary | Practise a defined word set while tracking independent recall, hints and revealed answers separately | [Skill instructions](skills/latin-vocabulary/SKILL.md) |


## What changed in this draft

| Problem | Teaching change | A useful check |
| --- | --- | --- |
| A correct reply can sound different from the sample | [Change the speaker or listener](skills/latin-conversation/references/teaching-guide.md) | Can several people read one book together? |
| A single ending can fit different scenes | [Compare four readings](skills/latin-grammar/references/analysis-guide.md) | Can a learner point to a clue outside the word? |
| A second try can hide a first mistake | [Keep review separate](skills/latin-vocabulary/references/starter-words.md) | Does revealing an answer change the independent count? |

These changes were prepared with AI assistance. The checks below cover the written materials. A learner trial and independent review are still ahead.

## Usage


Each `skills/<name>/` directory is a self-contained package. Import the whole directory, including `references/`, into the skill location supported by your AI tool. Follow that tool's current installation documentation; no unverified universal install command is provided here.


Try one of these requests:


- Conversation: “I am a complete beginner. Help me practise one Latin greeting with English hints.”
- Grammar: “Does puellae always mean girls? Explain the possible readings.”
- Vocabulary: “Ask five questions from the bundled word list, one at a time. Track answers reached with hints separately.”


`agents/openai.yaml` provides optional display metadata for a specific host tool; it is not proof of compatibility. The teaching workflow lives in `SKILL.md`. See the [behaviour evaluation scenarios](docs/skill-evaluation.md) for validation criteria.


Repository documentation, skill instructions, metadata and contribution text are maintained in English. Latin examples retain their original language. During practice, skills follow the learner's requested explanation language.


## Models and costs


Your AI tool reads the skill instructions and local references. Model calls use your own subscription or API allowance. The skills require no Latinviva account and do not call company model APIs, Dify, speech services or backend services. There is no company-funded model fallback.


The skills include no usage telemetry, do not upload learning records and do not access your App history. Local notes outside the current conversation are saved only when you request them. Downloading skill files does not make model usage free.


## Content and licensing


The references are small original teaching drafts, not exports of the App's private question bank or Dify prompts. Sentences are constructed teaching examples, not ancient quotations, certified assessments or records of real host-tool tests.


Licences for code and teaching materials have not yet been selected. Access to these files does not itself grant an open-source licence. Licensing and compatibility documentation must be completed before a formal release; see the [release checklist](docs/release-checklist.md).


## Local validation


Requires Python 3.9 or newer. No third-party packages, model calls or network access are needed:


```bash
python3 scripts/validate.py
python3 scripts/test_lessons.py
```


The first command checks package structure, the catalog and documentation links. The second checks the authored sentence pairs, speaker changes, word set and scoring categories. Run the [evaluation scenarios](docs/skill-evaluation.md) in a target AI tool to test its actual replies.

