import re
import joblib

FREE_MAIL = r"@(gmail|yahoo|outlook|hotmail|rediffmail)\.(com|in)"
SHORT_URL = r"(bit\.ly|tinyurl|t\.co|goo\.gl|cutt\.ly|rb\.gy)"
SUS_LINK = r"https?://[^\s]*\.(xyz|top|click|work|buzz|apk)\b|\.apk\b"

# Each rule: (name, regex pattern, explanation shown to the user)
RULES = [
    ("Asks for money",
     r"(registration|processing|security|training|joining|courier|activation|visa|medical|kit|uniform|deposit)\W+(\w+\W+){0,3}(fee|charge|deposit|amount)"
     r"|\bpay\b.{0,25}\b(rs|inr|rupees)"
     r"|\b(send|deposit)\b.{0,15}\b(rs|inr)\b"
     r"|\b(rs|inr)\.?\s?\d[\d,]*\s*(registration|fee|deposit|security)",
     "Genuine companies never ask candidates to pay money for a job."),
    ("Urgency / pressure",
     r"today only|last date|limited (seats|slots|offer)|few seats|hurry|urgent|expires?|within \d+ hours|tonight|final reminder|reply fast",
     "Scammers create panic so you do not think or verify."),
    ("Unrealistic earnings",
     r"earn\s+(rs\.?\s?)?\d[\d,]*\s*(daily|per day|weekly|monthly)|daily\s+\d+|\d+\s*lakh\s*per month|100%\s*guarantee",
     "Very high income for easy work is a classic scam hook."),
    ("No interview / direct selection",
     r"without (an )?interview|no interview|direct (selection|joining)|directly selected|no experience needed",
     "Real hiring always has an interview or a test."),
    ("Free email / chat-app contact",
     FREE_MAIL + r"|telegram|whatsapp me|whatsapp group|personal gmail",
     "Companies use official domain emails, not Gmail or Telegram chats."),
    ("Suspicious link",
     SHORT_URL + "|" + SUS_LINK,
     "Shortened or odd-domain links can steal your data or install malware."),
    ("Asks for sensitive data",
     r"\botp\b|aadhaar|net ?banking|bank details|upi id|password|card number|cvv",
     "Never share OTP, Aadhaar or bank details for a job offer."),
]

# Signs of a genuine message
GOOD = [
    ("States that no fee is charged", r"no (fee|payment)|free via|not? (charged|required)|do not pay"),
    ("Mentions an official channel", r"official (email|domain|careers|portal)|careers@|placement cell|ms teams|via teams"),
]


def rule_flags(text):
    t = text.lower()
    hits = []
    for name, pattern, why in RULES:
        if re.search(pattern, t):
            hits.append((name, why))
    good = [name for name, pattern in GOOD if re.search(pattern, t)]
    return hits, good


def load_model(path="model.joblib"):
    return joblib.load(path)


def top_words(model, text, k=5):
    """Words that pushed the model towards SCAM."""
    vec = model.named_steps["tfidf"]
    clf = model.named_steps["clf"]
    X = vec.transform([text]).tocoo()
    names = vec.get_feature_names_out()
    coefs = clf.coef_[0]
    contrib = [(names[j], v * coefs[j]) for j, v in zip(X.col, X.data)]
    contrib.sort(key=lambda x: -x[1])
    return [w for w, c in contrib if c > 0][:k]


def predict(model, text):
    prob = float(model.predict_proba([text])[0][1])
    hits, good = rule_flags(text)
    rule_score = min(0.12 * len(hits), 0.36)
    final = min(1.0, max(0.0, prob + rule_score - 0.08 * len(good)))
    if final >= 0.65:
        verdict = "SCAM"
    elif final >= 0.4:
        verdict = "SUSPICIOUS"
    else:
        verdict = "LOOKS GENUINE"
    return {
        "verdict": verdict,
        "score": round(final, 3),
        "model_prob": round(prob, 3),
        "flags": hits,
        "good": good,
        "words": top_words(model, text),
    }