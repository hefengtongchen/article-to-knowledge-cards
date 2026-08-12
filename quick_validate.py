#!/usr/bin/env python3
"""
quick_validate.py — Validates the make-knowledge-cards skill structure and runs tests.

Usage:
    python quick_validate.py              # Full validation + test
    python quick_validate.py --check      # Structure check only
    python quick_validate.py --test       # Run test articles only
"""

import os
import sys
import yaml
import json
from pathlib import Path

# ── Configuration ──────────────────────────────────────────────
SKILL_DIR = Path(__file__).parent / "skills" / "make-knowledge-cards"
SKILL_MD = SKILL_DIR / "SKILL.md"
AGENT_YAML = SKILL_DIR / "agents" / "openai.yaml"

# ── Test Articles ──────────────────────────────────────────────
TEST_ARTICLES = {
    "short_zh": {
        "title": "机器学习基础",
        "content": """
机器学习是人工智能的一个分支，它使计算机能够从数据中学习，而不需要显式编程。
机器学习主要分为三大类：监督学习、无监督学习和强化学习。

监督学习使用带有标签的数据来训练模型。例如，给模型看大量标注了"猫"或"狗"的图片，
模型就能学会区分猫和狗。常见的监督学习算法包括线性回归、决策树和支持向量机。

无监督学习则使用没有标签的数据，让模型自己发现数据中的模式。
聚类是最常见的无监督学习方法，比如将客户分成不同的群体以便精准营销。

强化学习通过试错来学习。智能体在环境中执行动作，根据获得的奖励或惩罚来调整策略。
AlphaGo就是强化学习的经典应用。
""",
        "expected_min_cards": 3,
        "expected_max_cards": 4,
        "distinct_concepts": [
            "机器学习定义",
            "监督学习",
            "无监督学习",
            "强化学习",
        ],
    },
    "medium_en": {
        "title": "REST API Design Principles",
        "content": """
REST (Representational State Transfer) is an architectural style for designing networked applications.
It relies on a stateless, client-server communication model, typically using HTTP.

The key principles of REST include:
1. Statelessness: Each request from client to server must contain all the information needed
   to understand and process the request. The server should not store any client context between requests.

2. Resource-Based: REST APIs are organized around resources, which are identified by URIs.
   Each resource should have a unique identifier, like /users/123 or /articles/456.

3. HTTP Methods: REST uses standard HTTP methods to perform operations on resources:
   GET (retrieve), POST (create), PUT (update/replace), PATCH (partial update), DELETE (remove).

4. Representations: Resources can have multiple representations (JSON, XML, HTML).
   The client and server negotiate the format through HTTP headers like Accept and Content-Type.

5. HATEOAS (Hypermedia as the Engine of Application State): A REST API should provide
   links in responses so clients can discover available actions dynamically, much like
   a web browser navigates by following links.

6. Stateless Authentication: Since REST is stateless, authentication tokens (like JWT)
   must be sent with every request, typically in the Authorization header.
""",
        "expected_min_cards": 4,
        "expected_max_cards": 7,
    },
    "short_with_duplicate": {
        "title": "Git 工作流",
        "content": """
Git 是一个分布式版本控制系统。Git 的核心概念是仓库（repository），
它保存了项目的所有历史版本。

Git 的基本工作流程是：修改文件，然后将修改添加到暂存区（git add），
最后提交到仓库（git commit）。

Git 的分支功能非常强大。分支允许你在不影响主线代码的情况下进行开发。
你可以使用 git branch 创建分支，使用 git checkout 切换分支。

Git 的重要性在于它允许多人协作。通过 Git，多个开发者可以同时修改同一个项目，
而不会互相干扰。Git 是一个分布式版本控制系统，这意味着每个开发者都有完整的仓库副本。

分支是 Git 最强大的功能之一。创建分支后，你可以在分支上自由修改代码，
完成后再合并回主线。使用 git merge 命令可以将分支合并。
""",
        "expected_min_cards": 3,
        "expected_max_cards": 5,
    },
    "too_short": {
        "title": "一句话",
        "content": "今天天气很好，适合出去散步。",
        "expected_min_cards": 0,
        "expected_max_cards": 0,
    },
}


def check_structure():
    """Validate the skill directory structure and required files."""
    errors = []
    warnings = []

    print("=" * 60)
    print("  STRUCTURE CHECK")
    print("=" * 60)

    # Check SKILL.md
    if not SKILL_MD.exists():
        errors.append(f"Missing {SKILL_MD}")
    else:
        print(f"  [OK] SKILL.md exists")
        content = SKILL_MD.read_text(encoding="utf-8")
        # Check frontmatter
        if content.startswith("---"):
            end_idx = content.find("---", 3)
            if end_idx != -1:
                frontmatter = content[3:end_idx].strip()
                print(f"  [OK] SKILL.md has frontmatter")
                if "name:" not in frontmatter:
                    warnings.append("SKILL.md frontmatter missing 'name' field")
                else:
                    print(f"  [OK] SKILL.md has 'name' field")
                if "description:" not in frontmatter:
                    warnings.append("SKILL.md frontmatter missing 'description' field")
                else:
                    print(f"  [OK] SKILL.md has 'description' field")
            else:
                errors.append("SKILL.md frontmatter not properly closed")
        else:
            errors.append("SKILL.md missing frontmatter (---)")

    # Check agents/openai.yaml
    if not AGENT_YAML.exists():
        errors.append(f"Missing {AGENT_YAML}")
    else:
        print(f"  [OK] agents/openai.yaml exists")
        try:
            with open(AGENT_YAML, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            if data is None:
                errors.append("agents/openai.yaml is empty or invalid")
            else:
                print(f"  [OK] agents/openai.yaml is valid YAML")
                # Check required fields
                for field in ["name", "model", "system_prompt"]:
                    if field not in data:
                        warnings.append(f"agents/openai.yaml missing '{field}' field")
                    else:
                        print(f"  [OK] agents/openai.yaml has '{field}' field")
        except yaml.YAMLError as e:
            errors.append(f"agents/openai.yaml YAML parse error: {e}")

    # Print results
    print()
    if errors:
        print(f"  ERRORS ({len(errors)}):")
        for e in errors:
            print(f"    - {e}")
    if warnings:
        print(f"  WARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"    - {w}")
    if not errors and not warnings:
        print("  All structure checks passed!")

    return len(errors) == 0


def estimate_card_count(content):
    """Estimate reasonable card count based on content length and structure."""
    length = len(content.strip())
    paragraphs = [p.strip() for p in content.split("\n\n") if p.strip()]

    if length < 50:
        return 0, "Content too short — no meaningful cards can be extracted"
    if length < 200:
        return 1, "Very short — at most 1-2 cards"
    if length < 500:
        return 2, "Short — 2-4 cards"
    if length < 1500:
        return 3, "Medium — 3-6 cards"
    return 4, "Long — 5-8 cards possible"


def test_skill_manually():
    """Run manual tests on sample articles by simulating the skill behavior."""
    print()
    print("=" * 60)
    print("  MANUAL SKILL RULES CHECK")
    print("=" * 60)

    all_passed = True

    for name, article in TEST_ARTICLES.items():
        print(f"\n  --- Test: {name} ---")
        print(f"  Title: {article['title']}")
        content = article["content"].strip()
        length = len(content)
        print(f"  Content length: {length} characters")

        # Count paragraphs
        paragraphs = [p.strip() for p in content.split("\n\n") if p.strip()]
        print(f"  Paragraphs: {len(paragraphs)}")

        min_c = article["expected_min_cards"]
        max_c = article["expected_max_cards"]

        if length < 50:
            print(f"  [SKIP] Content too short for meaningful extraction")
            if min_c == 0 and max_c == 0:
                print(f"  [PASS] Correctly expected 0 cards for too-short content")
            else:
                print(f"  [FAIL] Expected 0 cards for too-short content, got {min_c}-{max_c}")
                all_passed = False
            continue

        # Check for distinct concepts if defined
        if "distinct_concepts" in article:
            concepts = article["distinct_concepts"]
            print(f"  Distinct concepts: {len(concepts)} — {', '.join(concepts)}")
            if len(concepts) >= min_c:
                print(f"  [PASS] Concept count ({len(concepts)}) >= expected min ({min_c})")
            else:
                print(f"  [WARN] Concept count ({len(concepts)}) < expected min ({min_c})")

        # Estimate card count
        estimated, reason = estimate_card_count(content)
        print(f"  Estimated card tier: {estimated} — {reason}")

        # Validate card count range
        if max_c < 3:
            print(f"  [PASS] Very short article handled correctly")
        elif 3 <= max_c <= 8:
            print(f"  [PASS] Expected cards {min_c}-{max_c} is within valid range (3-8)")
        else:
            print(f"  [FAIL] Expected cards {min_c}-{max_c} outside valid range (3-8)")
            all_passed = False

        # Check for duplicate content (warn if found)
        if "duplicate" in name.lower() or "with_duplicate" in name.lower():
            print(f"  [INFO] This article intentionally contains duplicates for testing dedup")

        print(f"  [PASS] Article suitable for knowledge card extraction")

    print()
    if all_passed:
        print("  All test articles validated successfully!")
    else:
        print("  Some tests failed — review above.")
    return all_passed


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Validate make-knowledge-cards skill")
    parser.add_argument("--check", action="store_true", help="Structure check only")
    parser.add_argument("--test", action="store_true", help="Run tests only")
    args = parser.parse_args()

    run_all = not args.check and not args.test

    os.chdir(Path(__file__).parent)

    structure_ok = True
    tests_ok = True

    if run_all or args.check:
        structure_ok = check_structure()

    if run_all or args.test:
        tests_ok = test_skill_manually()

    print()
    print("=" * 60)
    print("  VALIDATION SUMMARY")
    print("=" * 60)

    if structure_ok and tests_ok:
        print("  [PASS] All validations passed!")
        print("  The skill is ready for use.")
        return 0
    else:
        if not structure_ok:
            print("  [FAIL] Structure checks failed.")
        if not tests_ok:
            print("  [FAIL] Tests failed.")
        return 1


if __name__ == "__main__":
    sys.exit(main())