'''
Ajgar v1.0.0 Word Replace Algorithm
'''
import json, io, tokenize
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
def wordreplace(filename: str, keyjson=BASE_DIR / "keywords.json"):
    with open(keyjson, "r", encoding="utf-8") as f: keywords = json.load(f)
    with open(filename, "r", encoding="utf-8") as f: source = f.read()
    tokens = []
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type == tokenize.NAME and tok.string in keywords: tok = tok._replace(string=keywords[tok.string])
        tokens.append(tok)
    return tokenize.untokenize(tokens)
