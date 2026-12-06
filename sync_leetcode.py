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

    def solved_questions(self):
        """Return every problem marked solved in the authenticated account."""
        query = """query userProgressQuestionList($filters: UserProgressQuestionListInput) {
          userProgressQuestionList(filters: $filters) {
            totalNum
            questions { title titleSlug difficulty frontendId numSubmitted }
          }
        }"""
        skip = 0
        collected = []
        while True:
            data = self.graphql(query, {"filters": {
                "questionStatus": "SOLVED", "skip": skip, "limit": 50,
                "sortOrder": "DESCENDING", "sortField": "NUM_SUBMITTED",
            }})
            result = data.get("userProgressQuestionList")
            if result is None:
                raise RuntimeError("LeetCode did not return the authenticated solved-problem list")
            batch = result.get("questions") or []
            if not batch:
                break
            collected.extend(batch)
            skip += len(batch)
            if skip >= int(result.get("totalNum") or 0):
                break
            time.sleep(0.15)
        return collected

    def submissions_for_question(self, title_slug):
        """Fetch the full paginated submission history for one solved problem."""
        query = """query submissionList(
          $offset: Int!, $limit: Int!, $lastKey: String, $questionSlug: String!,
          $lang: Int, $status: Int
        ) {
          questionSubmissionList(
            offset: $offset, limit: $limit, lastKey: $lastKey,
            questionSlug: $questionSlug, lang: $lang, status: $status
          ) {
            lastKey
            hasNext
            submissions {
              id title titleSlug status statusDisplay lang langName timestamp
            }
          }
        }"""
        offset = 0
        last_key = None
        collected = []
        while True:
            data = self.graphql(query, {
                "offset": offset, "limit": PAGE_SIZE,
                "lastKey": last_key, "questionSlug": title_slug,
                "lang": None, "status": None,
            })
            result = data.get("questionSubmissionList")
            if result is None:
                raise RuntimeError("LeetCode did not return submission history for " + title_slug)
            batch = result.get("submissions") or []
            collected.extend(batch)
            if not result.get("hasNext") or not batch:
                break
            next_key = result.get("lastKey")
            if next_key == last_key and next_key is not None:
                raise RuntimeError("LeetCode submission-history pagination did not advance")
            last_key = next_key
            offset += len(batch)
            time.sleep(0.15)
        return collected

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
            code lang { name } timestamp statusCode question{title titleSlug questionId}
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


def openai_http_error_message(response):
    """Return a bounded API error description without request headers or secrets."""
    message = ""
    try:
        body = response.json()
        error = body.get("error", {}) if isinstance(body, dict) else {}
        if isinstance(error, dict):
            message = str(error.get("message") or error.get("type") or error.get("code") or "")
        elif error:
            message = str(error)
    except (ValueError, TypeError):
        message = ""
    if not message:
        message = re.sub(r"\\s+", " ", response.text or "").strip()
    message = re.sub(r"sk-[A-Za-z0-9_-]{10,}", "[REDACTED]", message)
    return "HTTP " + str(response.status_code) + " - " + (message[:350] or "No error details returned")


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
        response = None
        for attempt in range(3):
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
            if response.status_code not in (429, 500, 502, 503, 504):
                break
            # A quota/billing 429 is not transient; retrying cannot resolve it.
            try:
                api_error = response.json().get("error", {})
                api_error_code = api_error.get("code") if isinstance(api_error, dict) else None
            except (ValueError, TypeError, AttributeError):
                api_error_code = None
            if api_error_code == "insufficient_quota":
                break
            if attempt < 2:
                retry_after = response.headers.get("Retry-After", "")
                try:
                    delay = min(30, max(1, int(float(retry_after))))
                except (TypeError, ValueError):
                    delay = 2 ** attempt
                print("OpenAI temporary error:", openai_http_error_message(response),
                      "| retrying in", delay, "seconds")
                time.sleep(delay)
        if response is None:
            raise RuntimeError("OpenAI request did not execute")
        if not response.ok:
            print("OpenAI classification failed:", openai_http_error_message(response))
            return fallback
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
    except requests.RequestException as error:
        print("OpenAI network/request failure; using rule fallback:", type(error).__name__)
        return fallback
    except (ValueError, KeyError, TypeError) as error:
        print("OpenAI response parsing failure; using rule fallback:", type(error).__name__)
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


def reclassify_existing(client, metadata):
    """Re-run AI classification for files previously placed by the rule fallback."""
    fallback_reasons = {
        "No reliable rule-based match.",
        "Rule-based keyword fallback; verify against implementation.",
        "OpenAI key unavailable; rule-based candidate requires manual review.",
    }
    candidates = [
        (submission_id, item) for submission_id, item in metadata.items()
        if item.get("classification_reason") in fallback_reasons
    ]
    print("Previously fallback-classified submissions to recheck:", len(candidates))
    updated = 0
    for submission_id, item in candidates:
        source_path = Path(item.get("path", ""))
        if not source_path.is_file():
            print("Reclassification skipped; source file missing:", submission_id)
            continue
        try:
            source = source_path.read_text(encoding="utf-8")
            question_slug = item.get("title_slug", "")
            question = client.question(question_slug)
            title = question.get("title") or item.get("title") or question_slug
            tags = [tag.get("name", "") for tag in question.get("topicTags", [])]
            result = classify(title, clean(question.get("content", "")), source, tags)
            if result.get("reason") in fallback_reasons:
                continue
            language = str(item.get("language", "unknown")).lower()
            extension = EXT.get(language, slug(language))
            target = (
                Path("solutions") / result["primary_pattern"] / slug(question_slug)
                / ("submission-" + str(submission_id) + "." + extension)
            )
            if target != source_path:
                if target.exists():
                    print("Reclassification path conflict; preserving source:", submission_id)
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                source_path.replace(target)
            item["primary_pattern"] = result["primary_pattern"]
            item["secondary_patterns"] = result["secondary_patterns"]
            item["confidence"] = result["confidence"]
            item["classification_reason"] = result["reason"]
            item["leetcode_tags"] = tags
            item["path"] = target.as_posix()
            updated += 1
            print("Reclassified:", title, "=>", target)
            time.sleep(0.75)
        except Exception as error:
            print("Reclassification deferred:", submission_id, type(error).__name__)
    print("Existing submissions reclassified:", updated)
    return updated


def main():

    client = LeetCodeClient()
    state_path = Path("sync/state.json")
    metadata_path = Path("sync/metadata.json")
    state = read_json(state_path, {"known_submission_ids": []})
    metadata = read_json(metadata_path, {})
    known = {str(value) for value in state.get("known_submission_ids", [])} | set(metadata)

    pending = []
    solved = client.solved_questions()
    pages = 0
    for problem in solved:
        title_slug = problem.get("titleSlug")
        if not title_slug:
            continue
        items = client.submissions_for_question(title_slug)
        pages += 1
        for item in items:
            submission_id = str(item.get("id", ""))
            if submission_id and submission_id not in known and item.get("statusDisplay") == "Accepted":
                # Keep the problem slug from the authenticated progress list as a fallback.
                item["title_slug"] = title_slug
                pending.append(item)
        time.sleep(0.15)

    print("New accepted submissions:", len(pending), "| solved problems scanned:", pages)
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
            detail_language = details.get("lang")
            if isinstance(detail_language, dict):
                detail_language = detail_language.get("name")
            language = detail_language or summary.get("lang") or "unknown"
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

    reclassify_existing(client, metadata)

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
