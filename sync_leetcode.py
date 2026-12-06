import html, json, os, re, sys, time
from pathlib import Path

import requests

BASE = "https://leetcode.com"
GQL = BASE + "/graphql/"
PAGE_SIZE = 20
PATTERNS = [
    "Arrays-and-Hashing", "Two-Pointers", "Sliding-Window",
    "Prefix-Sum-and-Difference-Array", "Fast-and-Slow-Pointers",
    "Binary-Search", "Monotonic-Stack-and-Queue", "Intervals",
    "Linked-List", "Tree-Traversal-and-BST", "Backtracking",
    "Heap-and-Top-K", "Greedy", "Graph-BFS-DFS",
    "Topological-Sort-and-Union-Find", "Dynamic-Programming",
    "Trie", "Bit-Manipulation", "Math-and-Geometry", "Needs-Review",
]
EXT = {
    "java": "java", "python3": "py", "python": "py", "cpp": "cpp",
    "c++": "cpp", "c": "c", "javascript": "js", "typescript": "ts",
    "csharp": "cs", "golang": "go", "go": "go", "kotlin": "kt",
    "rust": "rs", "swift": "swift", "ruby": "rb", "php": "php",
    "scala": "scala", "dart": "dart", "mysql": "sql", "mssql": "sql",
    "oraclesql": "sql", "postgresql": "sql",
}
RULES = [
    ("Sliding-Window", ["sliding window", "minimum window", "longest substring"]),
    ("Two-Pointers", ["two pointer", "opposite ends", "container with most water", "three sum"]),
    ("Prefix-Sum-and-Difference-Array", ["prefix sum", "cumulative sum", "difference array", "range sum"]),
    ("Fast-and-Slow-Pointers", ["fast and slow", "cycle detection", "floyd"]),
    ("Monotonic-Stack-and-Queue", ["monotonic stack", "next greater", "next smaller", "largest rectangle"]),
    ("Binary-Search", ["binary search", "search space", "lower bound", "upper bound"]),
    ("Intervals", ["merge intervals", "overlapping intervals", "meeting rooms"]),
    ("Backtracking", ["backtrack", "permutation", "combination sum", "subsets"]),
    ("Heap-and-Top-K", ["priority queue", "top k", "kth largest", "min-heap", "max-heap"]),
    ("Topological-Sort-and-Union-Find", ["topological", "indegree", "union-find", "disjoint set"]),
    ("Graph-BFS-DFS", ["breadth-first", "depth-first", "bfs", "dfs", "connected components"]),
    ("Tree-Traversal-and-BST", ["binary tree", "binary search tree", "inorder", "preorder", "postorder"]),
    ("Dynamic-Programming", ["dynamic programming", "memoization", "tabulation", "optimal substructure"]),
    ("Greedy", ["greedy", "locally optimal"]),
    ("Trie", ["trie", "prefix tree"]),
    ("Bit-Manipulation", ["bitwise", "xor", "bit mask"]),
    ("Math-and-Geometry", ["geometry", "gcd", "prime", "modular arithmetic"]),
    ("Linked-List", ["linked list", "listnode", "reverse list"]),
    ("Arrays-and-Hashing", ["hash map", "hash set", "frequency count", "two sum"]),
]


def clean(value):
    value = re.sub(r"<(script|style).*?>.*?</\1>", " ", value or "", flags=re.I | re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", value))).strip()


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-") or "unknown"


class LeetCodeClient:
    def __init__(self):
        session_cookie = os.getenv("LEETCODE_SESSION", "").strip()
        csrf_token = os.getenv("LEETCODE_CSRF_TOKEN", "").strip()
        if not session_cookie:
            raise RuntimeError("Missing LEETCODE_SESSION GitHub Actions secret")
        self.session = requests.Session()
        self.session.cookies.set("LEETCODE_SESSION", session_cookie, domain=".leetcode.com")
        if csrf_token:
            self.session.cookies.set("csrftoken", csrf_token, domain=".leetcode.com")
            self.session.headers["x-csrftoken"] = csrf_token
        self.session.headers.update({
            "Referer": BASE + "/", "Origin": BASE,
            "User-Agent": "Mozilla/5.0 LeetCode-DSA-sync",
        })

    def history(self, offset):
        response = self.session.get(
            BASE + "/api/submissions/",
            params={"offset": offset, "limit": PAGE_SIZE}, timeout=30,
        )
        response.raise_for_status()
        data = response.json()
        if "submissions_dump" not in data:
            raise RuntimeError("Unexpected LeetCode submissions-history response")
        return data

    def graphql(self, query, variables):
        response = self.session.post(
            GQL, json={"query": query, "variables": variables}, timeout=30,
        )
        response.raise_for_status()
        data = response.json()
        if data.get("errors"):
            raise RuntimeError("LeetCode GraphQL returned errors")
        return data.get("data", {})

    def submission_details(self, submission_id):
        query = """query submissionDetails($submissionId:Int!){
          submissionDetails(submissionId:$submissionId){
            code lang timestamp statusCode question{title titleSlug questionId}
          }
        }"""
        details = self.graphql(query, {"submissionId": int(submission_id)}).get("submissionDetails")
        if not details or not details.get("code"):
            raise RuntimeError("Submission source code is unavailable")
        return details

    def question(self, title_slug):
        query = """query questionData($titleSlug:String!){
          question(titleSlug:$titleSlug){title titleSlug difficulty content topicTags{name}}
        }"""
        return self.graphql(query, {"titleSlug": title_slug}).get("question") or {}


def rule_based_classify(title, statement, code, tags):
    # Conservative fallback: keyword matches are not equivalent to code analysis.
    text = " ".join([title, statement, code[:10000], " ".join(tags)]).lower()
    for pattern, terms in RULES:
        if any(term in text for term in terms):
            return {
                "primary_pattern": pattern, "secondary_patterns": [],
                "confidence": 0.35,
                "reason": "Rule-based keyword fallback; verify against implementation.",
            }
    return {
        "primary_pattern": "Needs-Review", "secondary_patterns": [],
        "confidence": 0.0, "reason": "No reliable rule-based match.",
    }


def classify(title, statement, code, tags):
    fallback = rule_based_classify(title, statement, code, tags)
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        # A keyword-only guess is not strong enough to assign a final folder.
        # Keep the candidate as a secondary hint and send the item to review.
        candidate = fallback["primary_pattern"]
        if candidate != "Needs-Review":
            fallback["secondary_patterns"] = [candidate]
        fallback["primary_pattern"] = "Needs-Review"
        fallback["reason"] = "OpenAI key unavailable; rule-based candidate requires manual review."
        return fallback
    payload = {
        "allowed_patterns": PATTERNS,
        "problem_title": title,
        "problem_statement": statement[:9000],
        "leetcode_tags_supporting_only": tags,
        "submitted_solution": code[:14000],
        "task": (
            "Infer the actual algorithmic pattern from the problem statement and submitted "
            "source code. Inspect the core algorithm; do not classify from title or LeetCode "
            "tags alone. Select one primary pattern and up to three secondary patterns "
            "genuinely used. If evidence is insufficient, choose Needs-Review. Return JSON "
            "fields: primary_pattern, secondary_patterns, confidence (0-1), reason."
        ),
    }
    try:
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": "Bearer " + api_key},
            json={
                "model": os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
                "temperature": 0,
                "response_format": {"type": "json_object"},
                "messages": [
                    {"role": "system", "content": "You are an expert algorithmic-pattern analyst. Return JSON only."},
                    {"role": "user", "content": json.dumps(payload)},
                ],
            }, timeout=60,
        )
        response.raise_for_status()
        result = json.loads(response.json()["choices"][0]["message"]["content"])
        primary = result.get("primary_pattern")
        if primary not in PATTERNS:
            return fallback
        confidence = max(0.0, min(1.0, float(result.get("confidence", 0))))
        if confidence < 0.55:
            primary = "Needs-Review"
        secondary = [
            item for item in result.get("secondary_patterns", [])
            if item in PATTERNS and item != primary
        ][:3]
        return {
            "primary_pattern": primary, "secondary_patterns": secondary,
            "confidence": confidence, "reason": str(result.get("reason", ""))[:500],
        }
    except Exception as error:
        print("OpenAI classification unavailable; using rule fallback:", type(error).__name__)
        return fallback


def read_json(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def render_solution_index(metadata):
    rows = [
        "# LeetCode DSA — Pattern-based Solutions", "",
        "Accepted submissions synced from [pushkar_anand](https://leetcode.com/u/pushkar_anand/).",
        "Patterns are inferred from each problem statement and submitted source code; LeetCode tags are supporting signals only.", "",
    ]
    for pattern in PATTERNS:
        entries = sorted(
            (item for item in metadata.values() if item.get("primary_pattern") == pattern),
            key=lambda item: item.get("title", "").lower(),
        )
        if entries:
            rows.extend(["## " + pattern.replace("-", " "), ""])
            for item in entries:
                rows.append(
                    "- [" + item["title"] + "](" + item["problem_url"] + ") — "
                    + item.get("difficulty", "Unknown") + " | ["
                    + item.get("language", "Unknown") + "](" + item["path"] + ")"
                    + " | confidence " + str(round(item.get("confidence", 0), 2))
                )
            rows.append("")
    rows.extend([
        "Tracked accepted submissions: **" + str(len(metadata)) + "**", "",
        "Ambiguous classifications are placed in solutions/Needs-Review/. "
        "Each accepted attempt is retained by submission ID; existing files are not overwritten.", "",
    ])
    return "\n".join(rows)


def main():
    client = LeetCodeClient()
    state_path = Path("sync/state.json")
    metadata_path = Path("sync/metadata.json")
    state = read_json(state_path, {"known_submission_ids": []})
    metadata = read_json(metadata_path, {})
    known = {str(value) for value in state.get("known_submission_ids", [])} | set(metadata)

    pending = []
    offset = 0
    pages = 0
    while True:
        page = client.history(offset)
        items = page.get("submissions_dump", [])
        if not items:
            break
        page_ids = {str(item.get("id")) for item in items if item.get("id") is not None}
        if page_ids and page_ids.issubset(known):
            break
        for item in items:
            submission_id = str(item.get("id", ""))
            if submission_id and submission_id not in known and item.get("status_display") == "Accepted":
                pending.append(item)
        pages += 1
        if not page.get("has_next"):
            break
        offset += len(items)
        time.sleep(0.2)

    print("New accepted submissions:", len(pending), "| history pages scanned:", pages)
    failed_ids = []
    for summary in reversed(pending):
        submission_id = str(summary["id"])
        try:
            details = client.submission_details(submission_id)
            question_summary = details.get("question") or {}
            question_slug = question_summary.get("titleSlug") or summary.get("title_slug") or "unknown"
            question = client.question(question_slug)
            title = question.get("title") or summary.get("title") or question_slug
            tags = [tag.get("name", "") for tag in question.get("topicTags", [])]
            source = details["code"]
            language = details.get("lang") or summary.get("lang") or "unknown"
            classification = classify(title, clean(question.get("content", "")), source, tags)

            extension = EXT.get(language.lower(), slug(language))
            target = (
                Path("solutions") / classification["primary_pattern"]
                / slug(question_slug) / ("submission-" + submission_id + "." + extension)
            )
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                target.write_text(source.rstrip() + "\n", encoding="utf-8")

            metadata[submission_id] = {
                "submission_id": submission_id, "title": title,
                "title_slug": question_slug,
                "difficulty": question.get("difficulty") or "Unknown",
                "language": language,
                "timestamp": int(details.get("timestamp") or summary.get("timestamp") or 0),
                "primary_pattern": classification["primary_pattern"],
                "secondary_patterns": classification["secondary_patterns"],
                "confidence": classification["confidence"],
                "classification_reason": classification["reason"],
                "leetcode_tags": tags,
                "problem_url": "https://leetcode.com/problems/" + question_slug + "/",
                "path": target.as_posix(),
            }
            known.add(submission_id)
            print("Imported:", title, "=>", target)
            time.sleep(0.3)
        except Exception as error:
            failed_ids.append(submission_id)
            print("Submission deferred for retry:", submission_id, type(error).__name__)

    Path("sync").mkdir(exist_ok=True)
    state["known_submission_ids"] = sorted(
        known, key=lambda value: (0, int(value)) if value.isdigit() else (1, value)
    )
    state["last_attempt_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    state["last_run_failed_submission_ids"] = failed_ids
    state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    metadata_path.write_text(json.dumps(metadata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Keep the human-written README intact; generate the catalogue separately.
    Path("SOLUTIONS.md").write_text(render_solution_index(metadata) + "\n", encoding="utf-8")
    if failed_ids:
        print("Submissions deferred for retry:", len(failed_ids))


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("Sync failed:", type(error).__name__, str(error)[:200], file=sys.stderr)
        sys.exit(1)
