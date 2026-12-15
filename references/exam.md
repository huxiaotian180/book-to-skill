# exam.md — the exam paper

Lazy-loaded contract for the `exam.md` output. Read this before writing it — it is
generated in every run (`EXAM=1` unless the user opts out at Step 4).

## What it is — and is not

- **Is:** a paper the reader can actually sit — coverage note → per-unit cram sheet → questions by type → answer notes — all sourced from the `chapters/` you just wrote.
- **Is not:** a second summary (that is what `chapters/` are), a glossary dump, or an excuse to add outside knowledge. A definition the material never gives is not a definition you may put on a paper.
- The value is exam-shaped retrieval: one point per question, answerable from the chapter, checkable in 30 seconds.

## Delegate or write it yourself

Two acceptable paths, same output:

1. **Preferred — hand off to the bundled study/exam skill** ([`exam-ready/SKILL.md`](exam-ready/SKILL.md), or an installed `exam-ready` when the host can see one): pass it the chapter files as *the material* and the Chapter Index as *the scope*, then write its output into `exam.md` verbatim. Do not re-format what it returns.
2. **Fallback — write it yourself** using `## Output shape` below. Never invent a third structure.

Either way the rules in this file still apply — a delegate that wants outside knowledge does not override `## Coverage honesty`.

## Token discipline

1. Derive it from the chapter files and the Chapter Index you already wrote. **Never re-read `full_text.txt`** for this file — a second full pass costs more than the paper itself.
2. One topic = one question. Do not test the same sentence twice under two names.
3. Answer notes are ≤2 sentences per question. They are marking points, not the chapter.
4. **Budget scales with units and questions, not with pages.** ≈150 tokens per unit block (cram-sheet entry), ≈150 per question (stem + answer note), ≈300 for the coverage note and section headers. Measure, don't estimate:

   | language | hard stop | per unit block | per question |
   |---|---|---|---|
   | CJK | ~7,500 chars (`wc -m`) | ~280 chars | ~160 chars |
   | Latin | ~20,000 chars | ~800 chars | ~450 chars |

   A 14-unit book with 17 questions lands near 6,200 CJK chars; a 6-unit book near 3,000. That spread is expected, not drift. Over the cap on a *small* material means the cram sheet is re-telling the chapters — cut points, not fields.

5. `DEPTH=reference`, or a material under ~5 units → cut to 8–10 questions and say so in the coverage note. Scaling down is correct; padding to a fixed count is not.

## Coverage honesty

This is the one thing that makes the paper trustworthy — get it wrong and every other line becomes suspect.

- The coverage note comes from the **real** Chapter Index: which units exist, which were absent from the source, which one was truncated mid-way in the source text.
- Missing units → say "not in the material — not filled from outside knowledge". **Never write a question about a unit you did not read**, and never translate "missing" into "not examinable".
- **★ only where the material itself marks emphasis** (a chapter's `## Key Takeaways`, an author's explicit "记住 / 这是考点 / the point is"). If the material marks nothing, emit no ★ at all. Do not decorate every bullet.
- Exam type not specified → default to long-answer (名词解释 5 / 简答 10 / 论述 20) and state the default in the coverage note.

## Output shape

````markdown
## 材料覆盖说明
已覆盖：<units>. 材料中缺失：<units — 不补外部知识>. 题型：<default long-answer | as requested>.

## 一、考点速查（按 <unit>）
### <unit title>
Definition：<one sentence, from the chapter>
Key Points：<3–5 bullets; ★ only where the material marks emphasis>
Keywords：<terms the answer should contain>
写进卷面的句子：<1–2 sentences the reader can write verbatim>
对应试题：Q<n>、Q<n>

## 二、试题
### A. 名词解释（每题 5 分）
Q1. <term>
### B. 简答（每题 10 分）
Q<n>. <question>
### C. 论述 / 案例（每题 20 分）
Q<n>. <question>

## 三、答案要点（严格取自材料）
Q<n>：<≤2 sentences of marking points>
````

- Other languages: translate the labels, keep the order and the four sections.
- MCQ only if the user asked for it — replace 答案要点 with option-elimination notes rather than answers by letter alone.
- Every question must appear exactly once in the cram sheet under `对应试题`; every `对应试题` must point at an existing question. That two-way trace is what proves the paper covers the book rather than the model's memory.

## Verification

1. Each `Definition` and each answer note can be traced to a chapter; if not, delete the question.
2. Coverage note matches the Chapter Index one-to-one.
3. Question numbers are continuous; no dangling `对应试题`.
4. ★ appears only where the material emphasises — spot-check two.
5. Size is inside the budget (`wc -m`), not merely "looks short".

## Anti-patterns

- Copying `## Key Takeaways` into a numbered list and calling it a paper.
- Inventing a definition, statistic, or example the material never gives.
- Even question counts per unit — weight by point density instead.
- Writing "材料中缺失" as "本章不考".
- Answer notes that re-tell the chapter.
- Two questions dressed up as different when they test one point.
- Generating `exam.md` after the user explicitly declined it.
