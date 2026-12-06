# Leetcode-DSA

A pattern-first collection of my LeetCode solutions, organised for deliberate DSA practice and software-engineering interview preparation.

**LeetCode:** [pushkar_anand](https://leetcode.com/u/pushkar_anand/)  
**Repository owner:** [pushkaranand20](https://github.com/pushkaranand20)

## Goals

- Keep accepted LeetCode solutions backed up in GitHub.
- Organise problems by the **actual algorithmic pattern used by the solution**, not merely by LeetCode's topic tags.
- Preserve solutions across the programming languages used on LeetCode.
- Make it easy to revise related problem-solving techniques together.
- Maintain searchable problem metadata and avoid duplicate imports.

## Organisation: by solving pattern

Each problem is assigned one **primary pattern** for its folder and may have additional **secondary patterns** in its metadata. Classification considers the problem statement and the submitted source code. LeetCode tags are supporting context only; they do not determine the folder by themselves.

The initial pattern taxonomy is:

| Folder | What belongs here |
|---|---|
| `01-Arrays-and-Hashing/` | Array traversal, frequency maps, sets, indexing and hashing when these are the central technique |
| `02-Two-Pointers/` | Opposing pointers, same-direction pointers and in-place pointer-based scans |
| `03-Sliding-Window/` | Fixed- and variable-size windows over contiguous ranges |
| `04-Prefix-Sum-and-Difference-Array/` | Prefix/suffix aggregates, range sums and difference arrays |
| `05-Fast-and-Slow-Pointers/` | Cycle detection and linked-structure pointer-speed techniques |
| `06-Binary-Search/` | Search in sorted spaces, boundary search and binary search on the answer |
| `07-Monotonic-Stack-and-Queue/` | Monotonic structures, next/previous greater-or-smaller and window extrema |
| `08-Intervals/` | Merging, inserting, scheduling and reasoning over ranges |
| `09-Linked-List/` | Linked-list manipulation where pointer structure is the main focus |
| `10-Trees-and-BST/` | Tree traversals, recursion, BST properties and tree construction |
| `11-Backtracking/` | Recursive search over choices, combinations, permutations and constraint pruning |
| `12-Heap-and-Top-K/` | Priority queues, streaming extrema and top-k selection |
| `13-Greedy/` | Locally optimal decisions supported by a correctness argument |
| `14-Graphs-BFS-DFS/` | Graph traversal, connected components, shortest paths in unweighted graphs and grid traversal |
| `15-Topological-Sort-and-Union-Find/` | Dependency ordering, disjoint sets and connectivity |
| `16-Dynamic-Programming/` | Memoization, tabulation, state transitions and optimisation over subproblems |
| `17-Tries/` | Prefix trees and trie-based string lookup |
| `18-Bit-Manipulation/` | Bit masks, shifts, XOR and bitwise state |
| `19-Math-and-Geometry/` | Number theory, arithmetic, combinatorics and geometric reasoning |
| `20-Needs-Review/` | Low-confidence or ambiguous classifications awaiting manual review |

This taxonomy can evolve. If a solution uses multiple techniques, the classifier selects the technique that most directly explains the submitted algorithm's core logic and records the others as secondary patterns. A problem is not classified from its title alone.

## Solution layout

Solutions are stored under their primary pattern, then a problem-specific directory. Keep the language in the filename so multiple language submissions can coexist.

```text
Leetcode-DSA/
├── 01-Arrays-and-Hashing/
│   └── two-sum/
│       ├── solution.java
│       └── problem.md
├── 02-Two-Pointers/
│   └── container-with-most-water/
│       ├── solution.java
│       └── problem.md
├── 03-Sliding-Window/
├── ...
├── 20-Needs-Review/
├── metadata/
│   └── submissions.json
├── .github/
│   └── workflows/
│       └── leetcode-sync.yml
└── README.md
```

The current importer uses unnumbered pattern directory names under `solutions/`, with each accepted attempt stored as `submission-<id>.<ext>`. Existing files are not overwritten. The generated `SOLUTIONS.md` is a catalogue; this human-written README is preserved.

## Submission metadata

The sync process maintains `sync/metadata.json` (submission records) and `sync/state.json` (deduplication/checkpoint state). Each imported submission should record, when available:

- LeetCode submission ID (the deduplication key)
- Problem title, slug and URL
- Difficulty
- Programming language
- Submission timestamp
- Accepted status
- Primary pattern and secondary patterns
- Classification confidence and classifier source (LLM or rule-based fallback)
- Relative solution file path

If the same problem has multiple distinct accepted submissions, retain them as separate records/files rather than silently replacing one with another. Do not store session cookies, API keys, access tokens or other credentials in metadata.

## Automated synchronisation

The repository includes a GitHub Actions workflow at `.github/workflows/leetcode-sync.yml`:

1. **Initial backfill:** import all previously accepted submissions that LeetCode makes retrievable for the account.
2. **Daily sync:** check for newly accepted submissions every night at **11:30 PM India time (`Asia/Kolkata`)**.
3. **Retrieve source:** save the original submitted source code and detected language; do not reconstruct a solution from the problem statement.
4. **Infer the pattern:** analyse both the problem statement and submitted solution. Use LeetCode tags only as supporting evidence.
5. **Fallback:** if the LLM classifier is unavailable, use a rule-based classifier. Send uncertain cases to `20-Needs-Review/` rather than pretending the classification is certain.
6. **Deduplicate:** track submission IDs and sync checkpoints so reruns do not create duplicate imports.
7. **Retry failures:** failed individual submissions are left out of the successful-ID checkpoint and retried on a later run.
8. **Commit changes:** commit only newly added or intentionally updated files and metadata. A run with no changes should not create an empty commit.

The initial backfill is limited to submissions that can actually be retrieved from LeetCode. Availability and history depth may depend on LeetCode's current interfaces and account access.

## Security and secrets

**Never commit or share the values of private keys, passwords, session cookies, CSRF tokens, or API keys.**

Configure credentials only as encrypted **GitHub Actions repository secrets**. The workflow may refer to secret *names* such as:

- `LEETCODE_SESSION`
- `LEETCODE_CSRF_TOKEN` (only if required by the chosen LeetCode access method)
- `OPENAI_API_KEY`

These are variable names, not credential values. Never paste their values into source files, README content, issue comments, chat messages or workflow logs. Do not print environment variables or request headers in logs. Use GitHub's automatically provided `GITHUB_TOKEN` with the minimum repository permissions needed to commit the sync results; do not create or store a personal access token unless it is genuinely required.

If a credential is exposed, revoke or rotate it immediately.

## Current setup status

This README describes the target repository structure and automation behaviour. The scheduled workflow, classifier, historical importer and required repository secrets must be added/configured and tested before daily synchronisation can be considered active.

## Manual use

You can continue adding solutions manually at any time. Place each solution in the folder matching its primary solving pattern, use a descriptive problem slug, and update the submission metadata if the sync index is being maintained.

---

*The aim is not just to collect accepted answers, but to build a pattern-oriented record of how problems are solved and how those techniques connect.*
