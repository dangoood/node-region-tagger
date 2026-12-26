#!/usr/bin/env python3
"""Tag proxy node names by region using flags and keywords. Zero dependencies.

Usage:
  python3 node_region_tagger.py nodes.txt
  cat nodes.txt | python3 node_region_tagger.py -
  python3 node_region_tagger.py --json nodes.txt
"""
import argparse, json, re, sys
from collections import Counter, defaultdict

# region -> (flag emoji, keywords)
REGIONS = {
    "HK": ("🇭🇰", ["香港", "hong kong", "hongkong", "hk"]),
    "TW": ("🇹🇼", ["台湾", "台灣", "taiwan", "tw", "台北"]),
    "JP": ("🇯🇵", ["日本", "japan", "jp", "东京", "東京", "大阪", "tokyo", "osaka"]),
    "SG": ("🇸🇬", ["新加坡", "singapore", "sg", "狮城"]),
    "US": ("🇺🇸", ["美国", "美國", "united states", "usa", "us", "洛杉矶", "纽约", "硅谷", "los angeles", "new york", "san jose"]),
    "KR": ("🇰🇷", ["韩国", "韓國", "korea", "kr", "首尔", "seoul"]),
    "DE": ("🇩🇪", ["德国", "德國", "germany", "de", "法兰克福", "frankfurt"]),
    "GB": ("🇬🇧", ["英国", "英國", "united kingdom", "uk", "gb", "伦敦", "london"]),
    "FR": ("🇫🇷", ["法国", "法國", "france", "fr", "巴黎", "paris"]),
    "NL": ("🇳🇱", ["荷兰", "荷蘭", "netherlands", "nl", "阿姆斯特丹", "amsterdam"]),
    "AU": ("🇦🇺", ["澳大利亚", "澳洲", "australia", "au", "悉尼", "sydney"]),
    "CA": ("🇨🇦", ["加拿大", "canada", "ca", "多伦多", "toronto"]),
    "IN": ("🇮🇳", ["印度", "india", "in", "孟买", "mumbai"]),
    "BR": ("🇧🇷", ["巴西", "brazil", "br", "圣保罗", "sao paulo"]),
}

FLAG_TO_REGION = {flag: code for code, (flag, _) in REGIONS.items()}

def tag(name: str) -> str:
    for flag, code in FLAG_TO_REGION.items():
        if flag in name:
            return code
    low = name.lower()
    for code, (_, keywords) in REGIONS.items():
        for kw in keywords:
            if kw.isascii() and len(kw) <= 3:
                if re.search(rf"(?<![a-z]){re.escape(kw)}(?![a-z])", low):
                    return code
            elif kw in low:
                return code
    return "UNKNOWN"

def main() -> int:
    ap = argparse.ArgumentParser(description="Group proxy node names by inferred region.")
    ap.add_argument("file", nargs="?", default="-", help="input file, or - for stdin")
    ap.add_argument("--json", action="store_true", help="emit JSON")
    args = ap.parse_args()
    text = sys.stdin.read() if args.file == "-" else open(args.file, encoding="utf-8", errors="ignore").read()
    names = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    # If lines look like share links, use the #fragment as the display name.
    cleaned = []
    for n in names:
        if "://" in n and "#" in n:
            from urllib.parse import unquote
            cleaned.append(unquote(n.rsplit("#", 1)[1]) or n)
        else:
            cleaned.append(n)
    groups = defaultdict(list)
    for n in cleaned:
        groups[tag(n)].append(n)
    if args.json:
        print(json.dumps({"counts": dict(Counter({k: len(v) for k, v in groups.items()})), "groups": dict(groups)}, ensure_ascii=False, indent=2))
    else:
        for code in sorted(groups, key=lambda c: -len(groups[c])):
            flag = REGIONS.get(code, ("❓",))[0]
            print(f"{flag} {code}  ({len(groups[code])})")
            for n in groups[code]:
                print(f"  - {n}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
