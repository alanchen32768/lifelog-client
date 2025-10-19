import subprocess, threading, os, sys

data = {}
data.format_type = [1, 0, 0]

proc = subprocess.Popen(
    [os.path.expanduser('~/shizuku/rish')],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True, bufsize=1
)

terminal_cache = ""

def print_forever():
    for line in proc.stdout:
        sys.stdout.write(line)   # 不用 print，避免多层缓冲
        sys.stdout.flush()       # 实时上屏
        terminal_cache += line + "\n"

threading.Thread(target=print_forever, daemon=True).start()

# -------------- 发命令 --------------
cmds = [
    'echo "<item>"',
    'cat /proc/meminfo', 
    'dumpsys battery',
    'dumpsys activity activities | grep -E "mResumedActivity|mFocusedApp" -m 1',
    'echo "</item>"', 
    'input keyevent 25', 
]

for c in cmds:
    proc.stdin.write(c + '\n')
    proc.stdin.flush()

proc.stdin.write('exit\n')      # 让 rish 主动退出，否则 proc.wait() 永远堵
proc.stdin.flush()

proc.wait()
input()

