"""Fetch pages as plain text for the evidence step.

Usage: python3 -I scripts/fetch_pages.py <output_dir> <urls.txt>
One URL per line. Writes NN.txt per URL (URL, final URL, HTTP code, title, text) and prints a status line.
Output_dir must be new or empty and outside the repo (pages are untrusted data).
Pages that need scripts (empty text) or return 403 count as NOT opened.
"""
import sys, subprocess, re, html, pathlib
out = pathlib.Path(sys.argv[1]); out.mkdir(exist_ok=True)
urls = [l.strip() for l in open(sys.argv[2]) if l.strip()]
for i,u in enumerate(urls):
    r = subprocess.run(["curl","-sL","-m","30","-A","Mozilla/5.0 (research fetch)","-o","-","-w","\n@@%{http_code}@@%{url_effective}",u],capture_output=True)
    b=r.stdout.decode("utf-8","ignore"); body,_,tail=b.rpartition("\n@@")
    code,_,eff=tail.partition("@@")
    t=re.sub(r"(?is)<(script|style|noscript|svg|nav|footer|header)[^>]*>.*?</\1>"," ",body)
    m=re.search(r"(?is)<title[^>]*>(.*?)</title>",body); title=html.unescape(m.group(1).strip()) if m else ""
    t=re.sub(r"(?s)<[^>]+>"," ",t); t=html.unescape(t); t=re.sub(r"\s+"," ",t)
    (out/f"{i:02d}.txt").write_text(f"URL: {u}\nFINAL: {eff}\nHTTP: {code}\nTITLE: {title}\n\n{t}\n")
    print(i,code,len(t),title[:70],"|",u)
