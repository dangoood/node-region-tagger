# node-region-tagger

Zero-dependency Python CLI that groups proxy node names by inferred region,
using flag emoji and common Chinese/English keywords. Accepts plain name lists
or share links (the `#fragment` is used as the display name).

## Usage

```bash
python3 node_region_tagger.py nodes.txt
cat nodes.txt | python3 node_region_tagger.py -
python3 node_region_tagger.py --json nodes.txt
```

## Example

Input:

```text
🇭🇰 香港 01
Tokyo JP-02
vless://uuid@example.com:443#🇺🇸 Los Angeles 03
mystery-node
```

Output groups them under HK / JP / US / UNKNOWN with counts.

MIT licensed. Original code, no third-party dependencies.
