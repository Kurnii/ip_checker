import sys, subprocess, socket, re, time, shutil

ip = sys.argv[1] if len(sys.argv)>1 else input("IP: ").strip()
# ping
if sys.platform.startswith("win"):
    subprocess.run(["ping","-n","1","-w","300",ip], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
else:
    subprocess.run(["ping","-c","1","-W","1",ip], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.4)

name = ""
try:
    name = socket.gethostbyaddr(ip)[0]
except:
    # netbios
    if sys.platform.startswith("win") and shutil.which("nbtstat"):
        try:
            out = subprocess.check_output(["nbtstat","-A",ip], encoding="utf-8", errors="ignore")
            for line in out.splitlines():
                m = re.match(r'^\s*([^\s]+)\s+\<..>\s+', line)
                if m:
                    name = m.group(1); break
        except:
            pass
    elif shutil.which("nmblookup"):
        try:
            out = subprocess.check_output(["nmblookup","-A",ip], encoding="utf-8", errors="ignore")
            for line in out.splitlines():
                m = re.match(r'^\s*([^\s]+)\s+\<..>\s+', line)
                if m:
                    name = m.group(1); break
        except:
            pass

# mac adress
mac = ""
try:
    out = subprocess.check_output(["arp","-a"], encoding="utf-8", errors="ignore")
    m = re.search(r''+re.escape(ip)+r'.*?([0-9A-Fa-f]{2}(?:[-:][0-9A-Fa-f]{2}){5})', out)
    if m:
        mac = m.group(1).replace('-',':').lower()
except:
    pass

print(f"{name or 'Unknown'},{mac or 'Unknown'}")
