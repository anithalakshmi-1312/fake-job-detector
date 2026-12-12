import pandas as pd, joblib
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, precision_recall_fscore_support, accuracy_score
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from detector import rule_flags, predict

df = pd.read_csv("data/messages.csv")
manual = df[df.source == "manual"]
templ = df[df.source == "template"]

# Test set = only hand-written messages (template messages are near-duplicates, they would inflate accuracy)
m_train, test = train_test_split(manual, test_size=0.4, stratify=manual.label, random_state=1)
train = pd.concat([m_train, templ])
print(f"train={len(train)}  test={len(test)}")


def build(clf):
    return Pipeline([
        ("tfidf", TfidfVectorizer(lowercase=True, ngram_range=(1, 2), sublinear_tf=True)),
        ("clf", clf),
    ])


results = {}
for name, m in {
    "Naive Bayes": build(MultinomialNB(alpha=0.3)),
    "Logistic Regression": build(LogisticRegression(C=8, max_iter=2000, class_weight="balanced")),
}.items():
    m.fit(train.text, train.label)
    pred = m.predict(test.text)
    p, r, f, _ = precision_recall_fscore_support(test.label, pred, average="binary", zero_division=0)
    results[name] = dict(accuracy=accuracy_score(test.label, pred), precision=p, recall=r, f1=f)

rule_pred = [1 if len(rule_flags(t)[0]) >= 2 else 0 for t in test.text]
p, r, f, _ = precision_recall_fscore_support(test.label, rule_pred, average="binary", zero_division=0)
results["Rules only (>=2 flags)"] = dict(accuracy=accuracy_score(test.label, rule_pred), precision=p, recall=r, f1=f)

final = build(LogisticRegression(C=8, max_iter=2000, class_weight="balanced"))
final.fit(train.text, train.label)
pred = final.predict(test.text)
print(classification_report(test.label, pred, target_names=["genuine", "scam"], zero_division=0))
cm = confusion_matrix(test.label, pred)
print("Confusion matrix:\n", cm)

blend_pred = [0 if predict(final, t)["verdict"] == "LOOKS GENUINE" else 1 for t in test.text]
p, r, f, _ = precision_recall_fscore_support(test.label, blend_pred, average="binary", zero_division=0)
results["Model + Rules (app)"] = dict(accuracy=accuracy_score(test.label, blend_pred), precision=p, recall=r, f1=f)

res = pd.DataFrame(results).T.round(3)
res.to_csv("results.csv")
print("\nComparison:\n", res)

# Final model for the app: trained on all data
deploy = build(LogisticRegression(C=8, max_iter=2000, class_weight="balanced"))
deploy.fit(df.text, df.label)
joblib.dump(deploy, "model.joblib")

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].imshow(cm, cmap="Blues")
ax[0].set_xticks([0, 1]); ax[0].set_yticks([0, 1])
ax[0].set_xticklabels(["genuine", "scam"]); ax[0].set_yticklabels(["genuine", "scam"])
ax[0].set_xlabel("Predicted"); ax[0].set_ylabel("Actual"); ax[0].set_title("Confusion matrix")
for i in range(2):
    for j in range(2):
        ax[0].text(j, i, cm[i, j], ha="center", va="center", fontsize=14)
res[["precision", "recall", "f1"]].plot.bar(ax=ax[1], rot=20)
ax[1].set_ylim(0, 1.05); ax[1].set_title("Model comparison")
plt.tight_layout(); plt.savefig("results.png", dpi=130)
print("Saved model.joblib and results.png")