import json,re
def run(root):
 text=(root/'lyrics.txt').read_text();words=re.findall(r"[A-Za-z']+",text.lower());freq={w:words.count(w) for w in set(words)};top=sorted(freq.items(),key=lambda x:-x[1])[:5];r={'word_count':len(words),'unique_words':len(freq),'top_repeated_words':top,'repetition_ratio':round(1-len(freq)/max(1,len(words)),3),'note':'Editorial analysis only; no automated artistic judgement'};p=root/'artifacts/lyric_report.json';p.parent.mkdir(exist_ok=True);p.write_text(json.dumps(r,indent=2));return p
