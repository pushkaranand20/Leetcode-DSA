import html, json, os, re, sys, time
from pathlib import Path
import requests

BASE = "https://leetcode.com"
GQL = BASE + "/graphql/"
PAGE_SIZE = 20
PATTERNS = ["Arrays-and-Hashing","Two-Pointers","Sliding-Window","Prefix-Sum-and-Difference-Array","Fast-and-Slow-Pointers","Binary-Search","Monotonic-Stack-and-Queue","Intervals","Linked-List","Tree-Traversal-and-BST","Backtracking","Heap-and-Top-K","Greedy","Graph-BFS-DFS","Topological-Sort-and-Union-Find","Dynamic-Programming","Trie","Bit-Manipulation","Math-and-Geometry","Needs-Review"]
EXT = {"java":"java","python3":"py","python":"py","cpp":"cpp","c++":"cpp","c":"c","javascript":"js","typescript":"ts","csharp":"cs","golang":"go","go":"go","kotlin":"kt","rust":"rs","swift":"swift","ruby":"rb","php":"php","scala":"scala","dart":"dart","mysql":"sql","mssql":"sql","oraclesql":"sql","postgresql":"sql"}
RULES = [
 ("Sliding-Window",["sliding window","minimum window","longest substring"]),
 ("Two-Pointers",["two pointer","opposite ends","container with most water","three sum"]),
 ("Prefix-Sum-and-Difference-Array",["prefix sum","cumulative sum","difference array","range sum"]),
 ("Fast-and-Slow-Pointers",["fast and slow","cycle detection","floyd"]),
 ("Monotonic-Stack-and-Queue",["monotonic stack","next greater","next smaller","largest rectangle"]),
 ("Binary-Search",["binary search","search space","lower bound","upper bound"]),
 ("Intervals",["merge intervals","overlapping intervals","meeting rooms"]),
 ("Backtracking",["backtrack","permutation","combination sum","subsets"]),
 ("Heap-and-Top-K",["priority queue","top k","kth largest","min-heap","max-heap"]),
 ("Topological-Sort-and-Union-Find",["topological","indegree","union-find","disjoint set"]),
 ("Graph-BFS-DFS",["breadth-first","depth-first","bfs","dfs","connected components"]),
 ("Tree-Traversal-and-BST",["binary tree","binary search tree","inorder","preorder","postorder"]),
 ("Dynamic-Programming",["dynamic programming","memoization","tabulation","optimal substructure"]),
 ("Greedy",["greedy","locally optimal"]),("Trie",["trie","prefix tree"]),
 ("Bit-Manipulation",["bitwise","xor","bit mask"]),("Math-and-Geometry",["geometry","gcd","prime","modular arithmetic"]),
 ("Linked-List",["linked list","listnode","reverse list"]),("Arrays-and-Hashing",["hash map","hash set","frequency count","two sum"])
]

def clean(s):
    s = re.sub(r"<(script|style).*?>.*?</\1>", " ", s or "", flags=re.I|re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def slug(s):
    return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-") or "unknown"

class LC:
    def __init__(self):
        session = os.getenv("LEETCODE_SESSION","").strip()
        csrf = os.getenv("LEETCODE_CSRF_TOKEN","").strip()
        if not session:
            raise RuntimeError("Missing LEETCODE_SESSION secret")
        self.s = requests.Session()
        self.s.cookies.set("LEETCODE_SESSION",session,domain=".leetcode.com")
        if csrf:
            self.s.cookies.set("csrftoken",csrf,domain=".leetcode.com")
            self.s.headers["x-csrftoken"] = csrf
        self.s.headers.update({"Referer":BASE+"/","Origin":BASE,"User-Agent":"Mozilla/5.0 LeetCode-DSA-sync"})
    def history(self,offset):
        r=self.s.get(BASE+"/api/submissions/",params={"offset":offset,"limit":PAGE_SIZE},timeout=30)
        r.raise_for_status()
        data=r.json()
        if "submissions_dump" not in data:
            raise RuntimeError("Unexpected submissions-history response")
        return data
    def gql(self,q,v):
        r=self.s.post(GQL,json={"query":q,"variables":v},timeout=30)
        r.raise_for_status()
        data=r.json()
        if data.get("errors"):
            raise RuntimeError("LeetCode GraphQL returned errors")
        return data.get("data",{})
    def details(self,sid):
        q="""query submissionDetails($submissionId:Int!){submissionDetails(submissionId:$submissionId){code lang timestamp statusCode question{title titleSlug questionId}}}"""
        d=self.gql(q,{"submissionId":int(sid)}).get("submissionDetails")
        if not d or not d.get("code"):
            raise RuntimeError("Source code unavailable")
        return d
    def question(self,slug):
        q="""query questionData($titleSlug:String!){question(titleSlug:$titleSlug){title titleSlug difficulty content topicTags{name}}}"""
        return self.gql(q,{"titleSlug":slug}).get("question") or {}

def fallback(title,statement,code,tags):
    text=" ".join([title,statement,code[:10000]," ".join(tags)]).lower()
    for pattern,terms in RULES:
        if any(term in text for term in terms):
            return {"primary_pattern":pattern,"secondary_patterns":[],"confidence":0.4,"reason":"Rule-based fallback; review recommended"}
    return {"primary_pattern":"Needs-Review","secondary_patterns":[],"confidence":0.0,"reason":"No reliable rule match"}

def classify(title,statement,code,tags):
    fb=fallback(title,statement,code,tags)
    key=os.getenv("OPENAI_API_KEY","").strip()
    if not key:
        return fb
    payload={"allowed_patterns":PATTERNS,"problem_title":title,"problem_statement":statement[:9000],
        "leetcode_tags":tags,"submitted_solution":code[:14000],
        "instruction":"Infer the actual algorithmic pattern from code and statement, not tags alone. Choose one primary pattern and up to three genuinely used secondary patterns. If uncertain choose Needs-Review. Return JSON with primary_pattern, secondary_patterns, confidence (0-1), reason."}
    try:
        r=requests.post("https://api.openai.com/v1/chat/completions",
            headers={"Authorization":"Bearer "+key},
            json={"model":os.getenv("OPENAI_MODEL","gpt-4.1-mini"),"temperature":0,
                "response_format":{"type":"json_object"},
                "messages":[{"role":"system","content":"You are an expert algorithmic-pattern analyst. Return JSON only."},
                    {"role":"user","content":json.dumps(payload)}]},timeout=60)
        r.raise_for_status()
        result=json.loads(r.json()["choices"][0]["message"]["content"])
        primary=result.get("primary_pattern")
        if primary not in PATTERNS:
            return fb
        confidence=max(0,min(1,float(result.get("confidence",0))))
        if confidence<0.55:
            primary="Needs-Review"
        return {"primary_pattern":primary,
            "secondary_patterns":[x for x in result.get("secondary_patterns",[]) if x in PATTERNS and x!=primary][:3],
            "confidence":confidence,"reason":str(result.get("reason",""))[:500]}
    except Exception as exc:
        print("OpenAI classifier fallback:",type(exc).__name__)
        return fb

def read_json(path,default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError,ValueError):
        return default

def main():
    lc=LC()
    state_path=Path("sync/state.json")
    metadata_path=Path("sync/metadata.json")
    state=read_json(state_path,{"known_submission_ids":[]})
    metadata=read_json(metadata_path,{})
    known={str(x) for x in state.get("known_submission_ids",[])} | set(metadata)
    pending=[]
    offset=0
    pages=0
    while True:
        page=lc.history(offset)
        items=page.get("submissions_dump",[])
        if not items:
            break
        ids={str(x.get("id")) for x in items if x.get("id") is not None}
        if ids and ids.issubset(known):
            break
        for item in items:
            sid=str(item.get("id",""))
            if sid and sid not in known and item.get("status_display")=="Accepted":
                pending.append(item)
        pages+=1
        if not page.get("has_next"):
            break
        offset+=len(items)
        time.sleep(.2)
    print("New accepted submissions:",len(pending),"history pages:",pages)
    for summary in reversed(pending):
        sid=str(summary["id"])
        try:
            details=lc.details(sid)
            qdata=details.get("question") or {}
            qslug=qdata.get("titleSlug") or summary.get("title_slug") or "unknown"
            question=lc.question(qslug)
            title=question.get("title") or summary.get("title") or qslug
            tags=[tag.get("name","") for tag in question.get("topicTags",[])]
            source=details["code"]
            language=details.get("lang") or summary.get("lang") or "unknown"
            result=classify(title,clean(question.get("content","")),source,tags)
            ext=EXT.get(language.lower(),slug(language))
            target=Path("solutions")/result["primary_pattern"]/slug(qslug)/("submission-"+sid+"."+ext)
            target.parent.mkdir(parents=True,exist_ok=True)
            if not target.exists():
                target.write_text(source.rstrip()+"\n",encoding="utf-8")
            metadata[sid]={"submission_id":sid,"title":title,"title_slug":qslug,
                "difficulty":question.get("difficulty") or "Unknown","language":language,
                "timestamp":int(details.get("timestamp") or summary.get("timestamp") or 0),
                "primary_pattern":result["primary_pattern"],"secondary_patterns":result["secondary_patterns"],
                "confidence":result["confidence"],"classification_reason":result["reason"],
                "leetcode_tags":tags,"problem_url":"https://leetcode.com/problems/"+qslug+"/",
                "path":target.as_posix()}
            known.add(sid)
            print("Imported:",title,"=>",target)
            time.sleep(.3)
        except Exception as exc:
            print("Submission",sid,"will be retried:",type(exc).__name__,str(exc)[:180])
    Path("sync").mkdir(exist_ok=True)
    state["known_submission_ids"]=sorted(known,key=lambda x:int(x) if x.isdigit() else x)
    state["last_successful_sync"]=time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())
    state_path.write_text(json.dumps(state,indent=2)+"\n",encoding="utf-8")
    metadata_path.write_text(json.dumps(metadata,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    rows=["# LeetCode DSA — Pattern-based Solutions","",
        "Accepted submissions synced from [pushkar_anand](https://leetcode.com/u/pushkar_anand/).",
        "Patterns are inferred from each problem statement and submitted source code; LeetCode tags are supporting signals only.",""]
    for pattern in PATTERNS:
        entries=sorted([v for v in metadata.values() if v["primary_pattern"]==pattern],key=lambda x:x["title"].lower())
        if entries:
            rows += ["## "+pattern.replace("-"," "),""] 
            for item in entries:
                rows.append("- ["+item["title"]+"]("+item["problem_url"]+") — "+item["difficulty"]+
                    " | ["+item["language"]+"]("+item["path"]+") | confidence "+str(round(item["confidence"],2)))
            rows.append("")
    rows += ["Tracked accepted submissions: **"+str(len(metadata))+"**","",
        "Ambiguous classifications are placed in solutions/Needs-Review/. Each accepted attempt is retained by submission ID; existing files are not overwritten.",""]
    Path("README.md").write_text("\n".join(rows),encoding="utf-8")

if __name__=="__main__":
    try:
        main()
    except Exception as exc:
        print("Sync failed:",type(exc).__name__,str(exc),file=sys.stderr)
        sys.exit(1)
