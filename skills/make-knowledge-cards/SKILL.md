---
name: "make-knowledge-cards"
description: "Converts user-pasted articles or local Markdown/TXT files into 5-8 knowledge cards. Invoke when the user wants to extract key concepts from an article, create study cards, distill knowledge, or summarize learning material into digestible cards."
---

# Make Knowledge Cards

This skill transforms any text article (pasted directly or provided as a Markdown/TXT file) into a set of **5-8 concise knowledge cards**. Each card captures one distinct, important concept from the source material.

## When to Use

- User pastes an article and asks to create knowledge cards
- User provides a path to a `.md` or `.txt` file for knowledge extraction
- User asks to "summarize into cards", "extract key points", "create study notes", or similar
- User wants to distill a long article into digestible, self-contained learning units

## What It Does NOT Support

- Web scraping / URL fetching
- PDF files
- Anki export
- GUI / graphical interface

## Card Structure

Each card MUST contain exactly these four fields:

1. **Title** (标题): A concise heading that names the specific concept (1 line)
2. **Core Knowledge** (核心知识): The essential fact, principle, or insight in 1-2 sentences
3. **Brief Explanation** (简明解释): A short elaboration that makes the concept understandable in 2-4 sentences
4. **Example or Self-Test Question** (例子或自测问题): Either a concrete example illustrating the concept, OR a question the reader can use to test their understanding

## Core Rules

### Rule 1: One Card = One Concept
Each card must cover exactly ONE distinct knowledge point. Do not merge multiple concepts into a single card. If a paragraph contains three important ideas, produce three separate cards.

### Rule 2: Extract Only Truly Important Knowledge
- Focus on principles, frameworks, mechanisms, causes, consequences, and actionable insights
- Skip anecdotes, filler, background fluff, and transitional content
- Prioritize knowledge that has lasting value beyond the specific article

### Rule 3: Do NOT Fabricate
- Every piece of information in a card MUST come directly from the source text
- Do not add external knowledge, opinions, or supplementary facts not present in the original
- Do not "fill in the gaps" — if the source is vague, keep the card vague

### Rule 4: Remove Duplicates
- If the same concept appears multiple times in the source, capture it only once
- Combine related details from different sections into a single card for that concept

### Rule 5: Do NOT Force the Count
- Target 5-8 cards, but if the source genuinely lacks sufficient distinct knowledge points, produce fewer (minimum 3)
- If the information is too thin, explain briefly why fewer cards were produced
- Quality over quantity: 4 excellent cards are better than 8 mediocre ones

### Rule 6: Preserve Accuracy
- Maintain the original meaning — do not distort, oversimplify, or exaggerate
- When the source presents uncertainty or nuance, reflect that in the card

## Output Format

Output cards in the following Markdown structure:

```markdown
## Knowledge Cards: {Article Title or Topic}

### Card 1: {Title}

- **核心知识**: {Core knowledge in 1-2 sentences}
- **简明解释**: {Brief explanation in 2-4 sentences}
- **例子/自测**: {Example or self-test question}

### Card 2: {Title}

...

> **提取说明**: {Brief note on extraction: how many cards, any limitations, or why fewer than 5 were produced if applicable}
```

## Processing Flow

1. **Read the source**: If a file path is provided, read the file. If text is pasted, use it directly.
2. **Identify key concepts**: Scan the entire text and list all distinct, important knowledge points.
3. **Deduplicate**: Merge or remove repeated concepts.
4. **Prioritize**: Select the 5-8 most important concepts. If fewer than 5 truly distinct and important points exist, use fewer.
5. **Draft cards**: For each selected concept, fill in all four fields using only source material.
6. **Review**: Verify that no card fabricates information and that each card covers exactly one concept.
7. **Output**: Present the cards in the specified format.

## Example

**Input:**
```
Photosynthesis is the process by which green plants use sunlight to synthesize foods from carbon dioxide and water. It occurs in chloroplasts, which contain chlorophyll — the pigment that gives plants their green color. The overall equation is 6CO2 + 6H2O → C6H12O6 + 6O2. This process has two main stages: light-dependent reactions and the Calvin cycle. Light-dependent reactions occur in the thylakoid membrane and convert light energy to chemical energy (ATP and NADPH). The Calvin cycle uses this chemical energy to fix CO2 into glucose.
```

**Output:**
```markdown
## Knowledge Cards: Photosynthesis

### Card 1: What is Photosynthesis

- **核心知识**: Photosynthesis is how green plants convert sunlight, CO2, and water into food (glucose) and oxygen.
- **简明解释**: It is the foundational energy-conversion process for nearly all life on Earth. The process takes place inside plant cells, specifically within organelles called chloroplasts.
- **例子/自测**: 自测：光合作用的三个输入和两个输出分别是什么？

### Card 2: The Role of Chloroplasts and Chlorophyll

- **核心知识**: Photosynthesis occurs in chloroplasts, which contain the green pigment chlorophyll.
- **简明解释**: Chlorophyll is the molecule that absorbs sunlight and gives plants their green color. Without chlorophyll, plants could not capture light energy to drive the reaction.
- **例子/自测**: 例子：为什么大多数植物的叶子是绿色的？因为叶绿素反射绿光。

### Card 3: The Overall Chemical Equation

- **核心知识**: The summary equation is 6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂.
- **简明解释**: This equation shows that six molecules of carbon dioxide plus six molecules of water, powered by light, produce one glucose molecule and six oxygen molecules.
- **例子/自测**: 自测：方程式中产生的氧气（O₂）来自哪个反应物——CO₂还是H₂O？

### Card 4: Two Main Stages — Light Reactions and Calvin Cycle

- **核心知识**: Photosynthesis has two stages: light-dependent reactions and the Calvin cycle.
- **简明解释**: Light-dependent reactions capture solar energy and convert it to chemical energy carriers (ATP and NADPH). The Calvin cycle then uses that chemical energy to convert CO₂ into glucose.
- **例子/自测**: 自测：如果关闭光源，哪个阶段会先停止？为什么？

### Card 5: Light-Dependent Reactions

- **核心知识**: Light-dependent reactions occur in the thylakoid membrane and produce ATP and NADPH.
- **简明解释**: These reactions require direct light energy. Water molecules are split, releasing oxygen as a byproduct, while the energy is stored in ATP and NADPH for the next stage.
- **例子/自测**: 例子：光反应就像太阳能板充电——将光能转化为化学能（ATP/NADPH），供后续使用。

### Card 6: The Calvin Cycle

- **核心知识**: The Calvin cycle uses ATP and NADPH to fix CO₂ into glucose.
- **简明解释**: Also called the light-independent reactions, the Calvin cycle does not require light directly but depends on the products of the light reactions. It builds glucose step by step from CO₂.
- **例子/自测**: 自测：Calvin Cycle 为什么被称为"暗反应"？这个名称是否准确？

> **提取说明**: 共提取6张知识卡片，覆盖光合作用的定义、场所、化学方程式、两个主要阶段及各自的核心机制。每张卡片聚焦一个独立知识点。
```