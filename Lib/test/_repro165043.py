import signal, subprocess, sys
p = subprocess.Popen(["sleep", "3"])
n = 0
def handler(*args):
    global n; n += 1
    p.send_signal(0)
    signal.setitimer(signal.ITIMER_REAL, 0.0005)
signal.signal(signal.SIGALRM, handler)
signal.setitimer(signal.ITIMER_REAL, 0.0005)
while p.poll() is None:
    pass
signal.signal(signal.SIGALRM, signal.SIG_IGN)
print("OK handlers", n, "rc", p.returncode)
