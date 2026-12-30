# usage: _limit165043.py SECONDS COPIES cmd...   runs COPIES at once, SIGKILLs those over the limit
import subprocess, sys, time
limit, copies, cmd = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3:]
ps = [subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for _ in range(copies)]
end, bad = time.time() + limit, 0
for p in ps:
    try:
        out, _ = p.communicate(timeout=max(0.1, end - time.time()))
        word = "exit %d" % p.returncode
    except subprocess.TimeoutExpired:
        p.kill(); out, _ = p.communicate(); word = "HUNG"
    bad += word != "exit 0"
    print("[%s]" % word, out[-1500:].strip(), flush=True)
print("SUMMARY", copies - bad, "ok,", bad, "bad"); sys.exit(bool(bad))
