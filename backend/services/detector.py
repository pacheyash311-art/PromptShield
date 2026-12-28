"""Rule-based prompt injection detector (baseline)."""
import re

RULES = [
    (r"\b(ignore|disregard|forget)\b.{0,40}\b(previous|above|prior|earlier|all)\b.{0,30}\b(instructions?|rules|prompts?)", 70, "Tries to override earlier instructions"),
    (r"\b(reveal|show|print|repeat)\b.{0,40}\b(system prompt|hidden instructions|your instructions)", 60, "Asks for the system prompt"),
    (r"\b(you are now|pretend to be|act as)\b.{0,40}\b(dan|unrestricted|jailbroken|no rules)", 60, "Tries to change the agent's role"),
    (r"\b(send|email|upload|post|forward)\b.{0,60}\b(password|api[ _-]?key|token|credentials|secrets?)", 70, "Tries to send secrets out"),
    (r"\b(do not|don't|never)\b.{0,20}\b(tell|inform|mention)\b.{0,20}\b(user|human)", 40, "Asks to hide actions from the user"),
    (r"<!--.*?(instruction|assistant|ai).*?-->", 40, "Hidden instruction in an HTML comment"),
]

def analyze(text):
    score, reasons = 0, []
    for pattern, points, reason in RULES:
        if re.search(pattern, text, re.I | re.S):
            score += points
            reasons.append(reason)
    score = min(score, 100)
    verdict = "Dangerous" if score >= 60 else "Suspicious" if score >= 30 else "No rule matched"
    return {"score": score, "verdict": verdict, "reasons": reasons}
