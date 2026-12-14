"""Submit prompts to Kie veo3_lite, poll, download results.
Usage: python3 -I kie_run.py submit <prompts.json> <outdir> [names...]
       python3 -I kie_run.py poll <outdir>
The proxy adds the real Authorization header for api.kie.ai."""
import json, os, sys, time, urllib.request

API = "https://api.kie.ai/api/v1/veo"
HDR = {"Authorization": "Bearer placeholder", "Content-Type": "application/json",
       "User-Agent": "asmr-test/1.0"}

def call(method, url, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers=HDR)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

def submit(prompts_path, outdir, names):
    prompts = json.load(open(prompts_path))
    os.makedirs(outdir, exist_ok=True)
    tasks_path = os.path.join(outdir, "tasks.json")
    tasks = json.load(open(tasks_path)) if os.path.exists(tasks_path) else {}
    for name in names or list(prompts):
        if name in tasks:
            print(name, "already submitted", tasks[name]); continue
        r = call("POST", API + "/generate", {"model": "veo3_lite", "prompt": prompts[name],
                                             "aspectRatio": "9:16", "aspect_ratio": "9:16"})
        tid = (r.get("data") or {}).get("taskId")
        print(name, "code", r.get("code"), "msg", r.get("msg"), "task", tid)
        if tid:
            tasks[name] = tid
            json.dump(tasks, open(tasks_path, "w"), indent=1)

def poll(outdir):
    tasks = json.load(open(os.path.join(outdir, "tasks.json")))
    pending = 0
    for name, tid in tasks.items():
        mp4 = os.path.join(outdir, name + ".mp4")
        if os.path.exists(mp4):
            continue
        r = call("GET", API + "/record-info?taskId=" + tid)
        d = r.get("data") or {}
        flag = d.get("successFlag")
        if flag == 1:
            urls = (d.get("response") or {}).get("resultUrls") or []
            if urls:
                req = urllib.request.Request(urls[0], headers={"User-Agent": "asmr-test/1.0"})
                with urllib.request.urlopen(req, timeout=120) as resp, open(mp4, "wb") as f:
                    f.write(resp.read())
                with open(os.path.join(outdir, name + ".url"), "w") as f:
                    f.write(urls[0])
                print(name, "downloaded", os.path.getsize(mp4))
        elif flag in (2, 3):
            print(name, "FAILED", d.get("errorMessage") or d.get("errorCode") or r.get("msg"))
        else:
            pending += 1
    print("pending", pending)

if __name__ == "__main__":
    if sys.argv[1] == "submit":
        submit(sys.argv[2], sys.argv[3], sys.argv[4:])
    else:
        poll(sys.argv[2])
