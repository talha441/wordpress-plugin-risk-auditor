#!/usr/bin/env python3
import argparse,json,re,sys,zipfile
PATTERNS={"eval":r"\beval\s*\(","shell_exec":r"\b(shell_exec|exec|system|passthru|popen)\s*\(","remote_include":r"(include|require)(_once)?\s*\(?\s*https?://","base64_obfuscation":r"base64_decode\s*\(\s*.{80,}","file_upload":r"\$_FILES","ajax_no_nonce_hint":r"wp_ajax_nopriv_"}
def analyze_files(files):
    findings=[]
    for name,text in files.items():
        for label,pat in PATTERNS.items():
            if re.search(pat,text):findings.append({"file":name,"risk":label})
    score=min(100,len(findings)*18)
    return {"score":score,"level":"High risk" if score>=54 else "Review carefully" if score>=18 else "No obvious risky patterns","findings":findings}
def analyze_zip(path):
    files={}
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            if n.endswith(".php"):
                try:files[n]=z.read(n).decode("utf-8","ignore")
                except Exception:pass
    return {"plugin_zip":path,"php_files":len(files),**analyze_files(files)}
def main():
    a=argparse.ArgumentParser();a.add_argument("zip");x=a.parse_args();print(json.dumps(analyze_zip(x.zip),indent=2));return 0
if __name__=="__main__":sys.exit(main())
