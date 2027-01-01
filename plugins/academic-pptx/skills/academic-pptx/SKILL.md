---
name: academic-pptx
description: 学术演示的内容与论证层规范。要做答辩幻灯片、会议报告、seminar、基金汇报、组会汇报，或要把论文、研究结果、数据集讲成一份站得住的 deck 时用。管行动式标题、ghost deck 测试、结果页一页一图、40 词上限、引文与 References 页、白底单色加无衬线字体的通信优先版式。不管 .pptx 文件怎么生成、也不管中文宣传型设计。触发词：答辩 PPT、学术汇报、会议 slides、seminar、thesis defense、academic presentation。
license: MIT
---

# Academic Presentations Skill

## How This Skill Works

This skill has two layers:

1. **This file** controls content, argument structure, and design standards for academic presentations. Read it fully before planning any slides.
2. **The delivery layer** controls how the file actually gets produced. In this library that is either the built-in `ppt` skill (Lark Slides, the default delivery) or the `pptx` skill (native .pptx via python-pptx). Pick one and read it before writing any code or creating any files.

**Always read both before writing any code or creating any files.**

---

## Quick Reference

| Task | Guide |
|------|-------|
| Content planning, argument structure, slide-by-slide rules | [content_guidelines.md](content_guidelines.md) |
| Per-slide-type patterns (title, methods, results, etc.) | [slide_patterns.md](slide_patterns.md) |
| Delivering as Lark Slides | built-in `ppt` skill |
| Delivering as a native .pptx file | `pptx` skill (python-pptx architecture) |

`slide_patterns.md` carries PptxGenJS examples from the upstream release. Treat that code as a layout and typography reference only: this machine has no `pptxgenjs`, and the local `pptx` skill builds files with python-pptx instead.

---

## Step 1: Identify Presentation Type

Before planning a single slide, determine which mode applies.

### Structured Argument (default for academic work)

Use for: conference papers, seminar talks, thesis defenses, dissertation chapters, grant briefings, internal lab presentations, policy briefings, consulting-style research deliverables.

**Priority order: argument structure, then data, then layout, then aesthetics.**

Follow [content_guidelines.md](content_guidelines.md) in full.

### Visual / Narrative

Use for: public engagement talks, science communication to non-specialist audiences, funding pitches to lay panels, event keynotes.

Follow the delivery layer's design-forward guidelines. Argument structure still matters, but visual storytelling and emotional engagement take priority.

### When in doubt

Default to **Structured Argument**. If the user mentions a paper, a study, a dataset, a thesis, a grant, or a conference, they almost certainly want structured argument mode.

---

## Step 2: Plan the Deck Before Creating Any Slides

Produce a slide-by-slide outline (title, action title, exhibit type) and confirm with the user if the deck is more than 10 slides or if the content is complex. Do not start building until the outline is agreed.

Use the ghost deck test during planning: read only the proposed action titles in sequence. They must tell the complete argument. If they don't, fix the outline before building.

---

## Step 3: Apply Design Standards

Academic presentations use **communication-first design**. These rules override the delivery layer's design-forward defaults.

### Color

- White background for all content slides.
- One sans-serif font throughout (Arial, Calibri, or Helvetica, confirm with the user or match their institution's template if provided).
- Maximum three colors: one primary, one accent, one for emphasis or alerts. Default: dark navy primary (`1F4E79`), mid-blue accent (`2E75B6`), white or off-white background.
- No decorative color gradients, no themed color palettes unless the user explicitly requests them.
- Use color to direct attention, highlighting the key finding on a chart or marking a callout box, not for decoration.

### Typography

| Element | Size | Weight |
|---------|------|--------|
| Action title | 24 to 28 pt | Bold |
| Section header | 20 to 22 pt | Bold |
| Body bullets | 20 pt | Regular |
| Chart labels and annotations | 16 to 18 pt | Regular |
| Source citations on slides | 12 to 14 pt | Regular, muted color |

Single font face. Use size and weight for hierarchy, never multiple typefaces.

### Layout

- Left-align all body text. Center only slide titles and axis labels.
- Consistent grid: all text boxes and figures align to the same margins (minimum 0.5 inch from slide edges).
- For result slides: figure on the left, interpretive bullets on the right. This matches natural left-to-right reading.
- White space is a signal of analytical clarity, so do not fill every inch.
- 16:9 widescreen is the default. Confirm with the user if they know the venue's aspect ratio.

### Avoid (Academic-Specific)

- **No decorative icons**: icons in colored circles, stock images, and clip art are inappropriate for analytical academic presentations.
- **No accent lines under titles**: use whitespace instead.
- **No color palettes chosen for aesthetic interest**: use institution colors or the minimal defaults above.
- **No full-bleed background images on content slides**: reserve them for title or section dividers only if desired.
- **No text-heavy slides**: if the audience is reading, they are not listening. Maximum about 40 words of body text per content slide.

---

## Step 4: Build and QA

Follow the delivery layer's QA procedure, then run whatever part of the toolchain exists on this machine:

- Content QA via `markitdown`: not installed here. If it is missing, extract slide text with python-pptx or by reading the generated file, and check it against the outline by hand.
- Visual QA via rendered slide images: `soffice` and `pdftoppm` are not installed here. If they are missing, ask the user to look at the deck, or open it in PowerPoint, instead of claiming a visual pass happened.
- Never report a QA step as done when the tool behind it was absent.

**Additionally, run the academic-specific checks:**

```
Academic QA checklist:
- Every content slide has an action title (complete sentence stating the takeaway)
- Ghost deck test passes (action titles alone tell the full argument)
- One exhibit per results slide, and each exhibit has a "so what" annotation
- Every borrowed figure or data point has an in-slide citation
- A References slide exists at the end
- Conclusions slide is the last non-appendix slide, not "Thank You" and not blank
- Contact information and/or QR code/link on the final slide
- Font sizes are readable from the back of a room (at least 20 pt body text)
- No decorative elements that do not carry content
- Section dividers or breadcrumb bar present for decks over 15 slides
```

---

## Key Principles (Summary)

**Action titles, not topic labels.** Every slide title is a complete sentence stating the takeaway. Reading titles alone should tell the whole argument (ghost deck test).

**One argument, made well.** Do not present the whole paper. Pick the claim that can be made convincingly in the allotted time. Everything else goes in the appendix.

**One insight per slide.** One exhibit per results slide. Highlight the key finding directly on the chart instead of making the audience hunt for it.

**Slides support speech, they do not replace it.** Body text is for orientation, not information transfer. The presenter carries the argument; the slide carries the evidence.

**Cite everything borrowed.** Academic integrity applies to slides. In-text citations on the slide, full references on the References slide.

**End on conclusions.** The conclusions slide stays on screen during Q&A. Never end on "Thank You" or a blank slide.

---

## Dependencies

Status on this machine (checked 2026-12-26):

- `markitdown[pptx]`: not installed
- `pptxgenjs` (npm global): not installed
- `python-pptx`: not installed
- LibreOffice `soffice`: not installed
- Poppler `pdftoppm`: not installed

None of these are required to plan a deck. They are only required for automated content extraction and visual QA.

---

## Boundary

This skill decides what goes on each slide and in what order, plus the academic design floor. It does not generate or edit the file, does not pick a venue-specific template, and does not cover Chinese promotional or marketing decks, for which `huashu-design` is the entry. For turning paper figures or a whole paper into a deck, `norman-paper-ppt` is the narrower entry.
