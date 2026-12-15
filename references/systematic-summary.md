# Faithful systematic summary (`systematic-summary.md`)

Read this before writing `systematic-summary.md` — it is generated in every run (`SUMMARY=1` unless the user opts out). Nothing else in the workflow depends on it.

## What it is, and what it is not

- The **fidelity layer**: it reproduces the material's own skeleton — the same modules, in the same order, under the author's own headings and numbering — so a reader who never opened the source sees the same framework the source gave.
- **Not** a second `chapters/*.md`. Chapters rewrite the material into a practitioner toolkit (`Core Idea` → `Frameworks` → `Anti-patterns`). The summary deliberately does the opposite: it keeps the author's structure, contrasts and emphasis and adds **zero** commentary.
- **Not** an exam paper. `exam.md` turns the chapters into questions and answer notes for self-testing; the summary states *what each unit says*, in the source's own order, with no questions and no coverage judgement.
- Both coexist and neither substitutes for the other. This is the one layer where "extract structure, not summaries" is intentionally inverted — see Quality Rule #1's carve-out.

## Trigger

Generate it in every run. Skip it only on an explicit opt-out:

- the user says `不要系统化总结` / `不要总结` / "skip the summary";
- `--no-summary` appears in the argument list;
- `BOOK_TO_SKILL_SUMMARY=0`.

Silence is **not** an opt-out. Do **not** turn it into a Step 4 question and do **not** upsell it in the Step 10 report.

## File and naming

- Path: `$SKILLS_HOME/<skill_name>/systematic-summary.md` — **always one file per skill**, never a `summaries/` directory. The filename is fixed English on purpose: filenames never follow the content language, even when the summary body is Chinese. Asking for `系统化总结` is the trigger phrase that loads it — the trigger stays in the source language, the path does not.
- **One source** → one `# <Source Title>` block, nothing wrapping it.
- **Multiple sources** → one `# <Source Title>` block per source, in extraction order, separated by `---`. Each block carries its own four-part structure and its own budget.
- Never merge two sources into one block, and never renumber one source's units with the other's numbering.

## Source header line (one per source)

Directly under `# <Source Title>`, a single blockquote line carries everything the summary block used to spend its opening on:

> `> 来源：<author / course / book> <lecture number or subtitle>（<form: 直播口述实录 / 书籍 / 讲义>, 约 <duration> / <pages> 页）；<extraction and transcript quality note>｜忠实还原：沿用原模块与编号，零评价。`

- **Every field needs a source.** `pages` comes from the run's `metadata.json`; the duration comes from the material's own words; the form and the author come from the title page or the transcript's self-introduction. A field you cannot source is omitted — never estimated, never rounded to a plausible number.
- **The quality note is mandatory when the text is one.** Oral-transcript sources get the settling claim (`讲稿为口语转写，有异体字、断行与少量无法还原的乱码，引文已做字形规范化与断行合并，乱码片段不还原`), so the later `（转写如此）` marks read as a declaration rather than an apology.
- **This line is the only home for 形态 meta** — form, duration, page count, audience, transcript quality. The summary block never restates them.
- **The closing clause is fixed**: `｜忠实还原：沿用原模块与编号，零评价`. It also stands in for the four-block contract when the source's part names replace the block names.

## Structure contract (per source)

Four logical blocks, in this order: `全文总结` → `逐部分还原` → `关系总结`（conditional）→ `核心结论`（conditional）. Number them as one flat Chinese sequence — `一、二、三、四` when each block is a single section, or `一…六` when the source names its parts as top-level sections (then each part gets its own number, as the source does). **Reuse the source's own numbering wherever it has one; never invent numbers where it does not.** The two conditional blocks exist only when the material gives them something of their own: omit either rather than filling it with repetition, and renumber the remaining blocks so the sequence stays unbroken.

**One heading, one number.** Each `##` carries exactly one ordinal: `## 二、<block name>`, or `## 二、<the source's own part name>` when the source's parts are the top level. Never stack two — `## 二、第一部分：…` leaves the reader unable to tell whether `二` or `第一部分` is the level, and it erases the block name altogether. If the source's part name replaces the block name, the four-block contract stays visible through the source header line and the part names themselves — never by adding a build note such as `以下二、三两块按…逐部分还原` to the summary prose (see 零评价).

1. `一、全文总结` — 3–6 lines written as a question–answer skeleton, never as narrative prose. It answers 分几部分 and 贯穿线是什么; 这是什么材料 is carried by the source header line above. If the source opens with a proposition of its own, that proposition becomes the closing blockquote.

   - **One line per top-level part: `<the source's own question>？——<what the part does or delivers>`.** Take the question from the author's wording so it stays quotable. The answer names an action and an output only (`以 X 为案例，拆解 Y 的作用机制`, `提出 N 项基础工作`) — never the reasoning or the evidence chain.
   - **A delivered set gets its own line.** When a part delivers named items, list them in a blockquote, names only, no gloss: `> 唤起专注、赋予意义、赢得信任、自我成长`.
   - **One bridging sentence when the items relate.** If one item is the base of another, or the set maps onto a named framework, say so in a single sentence (`其中 X 的基础是 Y；这 N 项对应…的几个策略`). No evaluation, no extension.
   - **Close with the source's own proposition.** A `核心主张：` line plus a blockquote carrying the author's total claim — usually a 分野 plus a boundary (`管理围绕…，领导力围绕…；不能解决所有问题，也不会成为充分必要条件，但会成为很多事情的必要条件`). This blockquote is what answers 贯穿线是什么.
   - **Everything finer stays in `二、逐部分还原`.** Case chains, principle lists, prerequisites, dimension lists never enter this block. Test: delete the sentence — if the reader still knows what the part does, cut it.
   - **Switch the numbering shape.** Enumerate the source's parts as `① ②` here, never `1. 2.`, so the block does not compete with the `##` / `###` arabic numbering.
   - Self-test: a reader who stops here can say which parts the material has, what each one delivers, and what the author's total claim is — without meeting a single case detail.

2. `二、逐部分还原` — one numbered section per top-level unit, reusing the source's own section names. Inside each unit, order by the source's actual form:

   | source form | how to reproduce |
   |---|---|
   | 编号 / 并列（第一、第二…；A、B、C…） | 逐条保留，不合并、不跳过、不以一句概括代替 |
   | 误区类 | 成对输出「误区：…／正解：…」 |
   | 对比类（A—B、管理—领导、问题—对策） | 逐条输出，表头沿用原文双方名称；对比项 ≥3 组时用表格 |
   | 阶段类 | 严格按阶段顺序，不重排 |
   | 案例 | 压成「情境—关键决策—关键行动—结果—启示」，删除叙事铺陈 |
   | 数据 / 金句 | 数字与专名照抄，不改写、不推算；说话人自述且无法核验的统计标注「作者自述」；金句加引号且逐字可定位 |

3. `三、关系总结` — only when the source itself draws the whole-material relation (e.g. 管理与领导力的关系). Reproduce the chain with `→`, each link locatable in the source. Omit the block entirely rather than inventing relations.
   A table records **contrast**; this block is named **relation**. When the source makes one thing lead to another, the `→` chain is mandatory and a table is only a supplement — two columns alone turn an upstream/downstream relation into a false parallel, a distortion that still looks faithful. Keep the block small but load-bearing: one lead sentence, the chain, at most one table.
4. `四、核心结论` — **conditional, and omitted more often than written.** Write it only when the material's final stretch adds a closing claim that `一、全文总结` does not already carry — a judgement, a directive, a recap the author frames as the takeaway — and quote that stretch. Two tests, in order: (a) does the stretch say something new, or does it repeat the `核心主张` / re-list the parts? (b) is the stretch itself subject matter, or course logistics (考试安排、下节预告、报名缴费)? Fail either and delete the whole block: a 收口 that repeats the summary's own claim is a duplicate, not a closing, and "the contract says four blocks" is never a reason to keep one. Your own takeaways do **not** belong here at any time; a synthesis goes into `一、全文总结` or into `chapters/`.

If the source has no numbering at all, group by natural logic and **never fabricate numbers or force a fixed framework**.

## Part anchoring — a part must read as an answer (hard)

A part heading is a question; the sections under it are the steps of the answer. Being faithful is not enough — if a reader cannot see the theme while scanning the section titles, the part has failed the reader even when every quote is correct.

- **Part lead.** The first thing under every part heading is one short paragraph stating (a) the question this part answers, in the author's own wording where the author asks it, and (b) the chain of steps the part takes, each step naming the section numbers it covers (`1—4 → 5 → 6—9 …`). Quote the author at the joints of the chain. This is a reading frame, not commentary: no thesis of your own, no evaluation, no advice.
- **Propositional section titles.** Every `###` title names what that section contributes to the chain — a claim, a turn, or an action — never a topic label. `案例与背景`、`内部状态与底色`、`赚钱悖论` are labels; `开场：先看一家很赚钱的公司`、`领导力绕的是能量，不是桌子`、`赚钱的代价：不容易做出正确的决策` are contributions. The source has no headings of its own, so retitling is allowed and expected; renumbering, reordering, and adding or merging sections to make the chain look tidy are not.

- **The chain must close.** Expand every range in the part lead into the numbers it covers, then compare that set against the part's actual `###` numbers: identical, no gap, no overlap, last range ending on the last section. A lead written before the sections were final is stale — re-derive it. A chain that stops at `27` while the part has `29` sections tells the reader the document ends early, and every quote below it reads as an appendix.
- **One section, one step.** Each `###` is exactly one step of that chain. If a section carries two steps the lead names separately, split it at the source's own turn — that restores the source's unit boundary and is allowed. If it carries less than one step, fold it. A section at roughly twice the part's median length is a split candidate; before deciding, check whether the source turns inside it.

Self-test: read only the part heading plus all its `###` titles, in order. They must reproduce the part's argument. If they read as a list of nouns, the part is not anchored — retitle the sections and add the lead. Then expand the lead's ranges and diff them against the actual `###` numbers: any number missing from the chain is a stale lead, not a section to delete.

Applies to `二、逐部分还原`. `一、全文总结` takes the question–answer skeleton from the Structure contract (part-per-line answers, a named set standing alone, one bridging sentence, a closing `核心主张` blockquote); `四、核心结论` stays the author's closing words, and disappears when those words only repeat the `核心主张`.

## Section lead sentences — opt-in readability tier (default off)

The default layer is quote cards: heading, then `- "引文"；"引文"`. That is maximally auditable and minimally readable — the reader has to do the induction. When the user asks for it (`每一节先给一句结论`、`读起来太像资料卡`、`要能直接读`), switch the file to this tier:

- **One sentence, immediately under the heading**: the section's conclusion in your own words, ~25–45 CJK characters, stating what the section establishes. Not what it is *about* (never `本节讲的是…`), not an evaluation (`很重要`、`讲得好`), no number or proper noun the body does not already carry.
- **The quotes stay untouched below it.** The sentence is a frame over the evidence, never a replacement: nothing may be dropped, merged or reworded to make the sentence tidier.
- **One sentence only.** If a section seems to need two, the section is mis-scoped — fix the heading, not the sentence count.
- **Apply to every `###` at once.** A half-applied tier reads worse than none.
- **Case sections state a conclusion too.** `讲者的案例从…开始` / "the case starts with" is narration, not a lead: it names what the section *contains*, which is the one thing a lead must never do. Say what the case establishes, and leave the plot in the bullets below.

This tier relaxes no fidelity rule: the sentence may not introduce a fact, a number, a quotation or a judgement the source does not support.

## Fidelity rules (hard)

Conflict order: **结构完整 > 逐字保真 > 语言润色**. Length is not a variable in this trade-off — see Length.

- **零评价** — no `我认为` / `值得注意的是` / `这说明`; no advice, no extension, no prediction. The author's metaphors and emphasis intensity are kept as-is. This also bars **editorial remarks about the document's own build** — `贯穿全课`、`全篇最重`、`本节讲的是`、`四块的分界讲者交代过`、`讲者的案例从…开始`: the reader came for the subject, not for the scaffolding.
- **引号即承诺** — anything in quotes must be locatable verbatim in the source. Unquoted text is paraphrase.
- **数字与专名不改写** — including units, currency, percentages and English terms.
- **不编造** — nothing outside the source. When two conflicting statements cannot be ranked, quote both with a bracketed note instead of adjudicating.
- **口语转写净化** — audience-interaction commands keep only the rhetorical intent (`在直播间写下X` → 强调 X); semantic repetition is merged but its emphasis preserved; garbled spans are dropped, never guessed at.

## What to leave out (hard)

- **事务性内容不入库** — 课时与模块分配、排课与考试时间、考勤、报名/学费/优惠、直播间操作指令、助教与教练的分工介绍、学员群通知：即使原文有、即使被编号或被单独成段，也不进入 summary。判据只有一条：删掉它，读者对作者框架的理解是否受损？不受损即删。
  但事务语境里承载观点的内容要留——作者借「学员问学费什么时候能赚回来」讲「想成为一个完整的人」，留下的是后半句，不是学费本身。
- **不写「原文 / 原稿 / 原话」这类元标注** — 整份文件本身就是原文还原，再标 `（原文）`、`（原文清单）`、`（原稿称）`、`（原话是…）`、`（原文如此）` 属于重复声明，一律不写。唯一例外：读者可能把转写瑕疵误判成你的笔误时，用不含这些字样的短语说明——`（转写如此）`、`（人名转写作「杜威」）`、`（转写重复「眼界」）`。

## Length

- **No hard cap. Fidelity decides.** Length follows the source's own structure: a two-hour lecture with six modules and seven contrast pairs runs long, a short article runs short. The only floor is structural completeness — every module, every numbered / parallel item, every case the source actually tells.
- **Never compress to hit a target and never expand to hit a minimum.** Compress only wording that carries no information (redundant lead-ins, repeated connectives, audience-interaction filler), and only after the module set is complete. When wording and completeness collide, completeness wins.
- **Compression order is fixed: 叙事铺陈 → 重复强调 → 客套与互动 → 定义与编号项（最后，且尽量不动）。** An enumerated or definitional stretch — principles, prerequisites, stages, numbered items — is what a reader cannot reconstruct on their own; a story they can. Compressing the first harder than the second inverts the file's purpose.
- **Test for inversion.** Compare each part's share of the source with its share of the summary. If a mostly-enumerative part ends up proportionally shorter than a mostly-narrative part, the compression went to the wrong place — however good each individual line looks. Re-read that part's source span before shipping.
- **This layer does not shrink with `DEPTH=reference`.** Fidelity is not optional depth; it is the whole point of the file.
- Multi-source skills: each source keeps its own natural length; the file may grow large and that is expected. Prefer precise reproduction over coverage padding, and never merge sources to save space.
- Derive from the chapters you just wrote, then read the source span for quotes, numbers and cases. The run's `full_text.txt` is kept in the skill (Step 8) — read it rather than guessing; there is no grep budget and no reason to reconstruct a quotation from memory. Before reporting, run `verify_quotes.py` on this file: check B (逐字可定位) is mechanical, and a MISS is fixed in the quote, never in the corpus.

## Self-check before writing (internal, never printed)

A–C 查字，D–L 查骨架。后九项刻意做成机械项：逐字可定位很容易验证，也很容易让人误以为整份文件没问题——骨架错的文件能通过全部引文校验。

A. 结构 — 原文有几个模块？每个模块的并列项是否全部出现？是否有并列项被压成一句泛泛表述？凡是“表格/标题已经表达了”而不单列的例子，一律算漏项。
B. 保真 — 每处引号内文字能否逐字定位？数字与专名是否保持原样？是否夹带了原文没有的评价或推论？
C. 取材 — 是否混进了课时分配、排课考试、教练介绍一类事务性内容？标题与正文里是否残留 `（原文）`、`（原稿称）`、`（原文如此）` 等元标注？
D. 主题 — 只读「部分标题 + 其下全部 `###` 标题」能否按序复述该部分的论证链？部分标题下是否有指明「回答什么问题 + 分几步、各步覆盖哪些编号」的引导段？若标题读起来像名词目录，视为不合格，改标题、补引导段，而不是加一句解释。
E. 可读档（仅启用时）— 每个 `###` 下是否都有一句首行结论？该句是否不含新事实、新数字、新评价？是否全量应用而非只改了几节？案例节的首句给的是结论还是情节复述？
F. 链条 — 把每个部分引导段的编号区间展开，与该部分实际的 `###` 编号做集合比较：无缺口、无重叠、末段落在最后一节？有缺口即重写引导段，不要在文末补一句解释。
G. 权重 — 每个部分内各节行数与该部分中位数相比：超过两倍的那一节，回源稿看它内部有没有转折点？有就拆，没有才留。
H. 收口 — `全文总结` 的 `核心主张` 引用块是否承担了收口（这是唯一的必选收口）？`核心结论` 若写了，是否含末段引文、且不是对 `核心主张` 的重复？仅为「四块得凑齐」而写，或末段本身只是考试安排、下节预告、报名缴费一类事务内容，即为该删未删。`关系总结`（存在时）是否含方向（`→`）而不是只有对照表？
I. 压缩 — 各部分的「摘要字数 ÷ 源稿字数」是否与其编号密度同向？定义与编号最多的部分被压得比叙事部分更狠，即为倒挂。
J. 编号 — 全篇是否只有一套阿拉伯数字编号？`###` 用数字，节内复述讲者编号必须换形（`①` 或「第一，」）；`##` 标题只带一个序号。
K. 总结骨架 — `一、全文总结` 是否逐条以源自己的提问起句、每条只给「做了什么 / 给出什么」的答案？并列项是否单列成引用块且不加解释？是否有承接句说明条目关系？是否有以 `核心主张：` 起句的引用块承载贯穿线？有没有任何一行在复述 `二` 里的案例链条、原则清单或前提条件？部分序号是否用了 `① ②` 而不是 `1. 2.`？
L. 来源行 — 标题下是否有唯一的 `> 来源：…｜忠实还原：沿用原模块与编号，零评价`？页数、时长、形态是否各有出处（`metadata.json` / 原文自述），有无估算或凑整数？转写类稿是否写了质量说明？正文里是否残留「这是什么材料」的复述？

Any failed item is fixed before the file is written.

## Downstream wiring

- List it under `Supporting Files` in the generated `SKILL.md`, and add a `How to Use` line: asking for `系统化总结` loads this file directly.
- Update / Fold-in: append a `# <Source Title>` block for genuinely new sources; when new content revises an existing source, edit that block in place and re-verify every quoted span. Never rewrite the other sources' blocks.
