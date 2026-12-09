#!/usr/bin/env python3
"""Frozen scorer — The One-Sentence Debugging Rule. BEKU 2026-12-09 ~07:35 WIB.
Jangan diubah sesudah draf ditulis. Kriteria mengikuti urutan juri RULES.txt.
Skor per kriteria 0-2, total /10. Lolos: total >= 8 DAN tidak ada kriteria 0.
Gate keras: >200 karakter ATAU bukan satu kalimat ATAU bukan debugging -> 0, GAGAL.
"""
import re
import sys

TRAPS = ["silent", "fail", "flaky", "reproduc", "assum", "environment", "drift",
         "race", "load", "machine", "commit", "bisect", "state", "order", "seed",
         "clock", "version", "variable", "data"]
VAGUE = ["read the error", "add more log", "be careful", "debug carefully",
         "never give up", "stay calm", "try harder", "be systematic"]


def is_one_sentence(text: str) -> bool:
    t = text.strip()
    # One sentence: exactly one sentence-terminating period/question/exclamation
    # at the very end (abbreviations aside); allow internal commas/colons/dashes.
    core = t.rstrip(".!?")
    return not re.search(r"[.!?](\s|$)", core)


def score(text: str) -> dict:
    n = len(text)
    out = {"chars": n, "k1": 0, "k2": 0, "k3": 0, "k4": 0, "k5": 0,
           "total": 0, "verdict": "GAGAL", "notes": []}
    low = text.lower()
    if n < 1 or n > 200 or not text.strip():
        out["notes"].append("GATE: panjang di luar 1-200 karakter")
        return out
    if not is_one_sentence(text):
        out["notes"].append("GATE: bukan satu kalimat")
        return out
    if not any(w in low for w in ["bug", "debug", "fail", "error", "crash", "fix"]):
        out["notes"].append("GATE: bukan aturan debugging")
        return out
    if any(v in low for v in VAGUE):
        out["notes"].append("peringatan: mengandung frasa samar yang RULES sebut rendah")
    # K1 on-subject
    out["k1"] = 2 if re.search(r"\b(debug|fix|bug|fail|error)\b", low) else 1
    # K2 specific trap
    hits = [t for t in TRAPS if t in low]
    out["k2"] = 2 if len(hits) >= 1 and re.search(
        r"(silent|flaky|assumption|drift|race|reproduc|environment|commit|bisect)", low) else 1
    out["notes"].append(f"jebakan terdeteksi: {hits}")
    # K3 concrete move: imperative verb + specific object
    out["k3"] = 2 if re.search(
        r"\b(assert|freeze|bisect|diff|serialize|list|test|replay|write down|find)\b", low) else 1
    # K4 crisp
    if n <= 190:
        out["k4"] = 2
    else:
        out["k4"] = 1
        out["notes"].append("panjang 191-200: masih lolos gate tapi kurang nyaman")
    # K5 leverage: narrows location / stops blind guessing
    out["k5"] = 2 if re.search(
        r"\b(bisect|diff|serialize|freeze|replay|narrow|vanish|found|point)\b", low) else 1
    out["total"] = out["k1"] + out["k2"] + out["k3"] + out["k4"] + out["k5"]
    out["verdict"] = "LOLOS" if out["total"] >= 8 and min(
        out["k1"], out["k2"], out["k3"], out["k4"], out["k5"]) > 0 else "GAGAL"
    return out


if __name__ == "__main__":
    for path in sys.argv[1:]:
        text = open(path, encoding="utf-8").read()
        print(path, score(text))
    if len(sys.argv) == 1:
        print("pakai: scorer.py <file-teks> [file-teks ...]")
