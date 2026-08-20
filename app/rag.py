from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
class LocalRAG:
    def __init__(self,knowledge_dir="knowledge"):
        self.dir=Path(knowledge_dir);self.dir.mkdir(exist_ok=True);self._load()
        if not self.documents:
            self._seed();self._load()
        self.vectorizer=TfidfVectorizer(stop_words="english",ngram_range=(1,2),max_features=5000)
        self.matrix=self.vectorizer.fit_transform([d["text"] for d in self.documents])
    def _seed(self):
        docs={
        "finance_policy.txt":"Invoices above INR 100,000 require finance manager approval. Vendor bank-detail changes require secondary verification. Refunds above INR 25,000 require supervisor approval. Verify invoice number, vendor, amount, tax and date.",
        "support_policy.txt":"Customer tickets should be categorized by issue and severity. Increase priority for financial impact, service outage, security concern or repeated unresolved contact. Refund requests must be verified against the order.",
        "compliance_policy.txt":"Sensitive documents require minimum necessary access. Potential privacy incidents should be escalated for human review. High-risk automated decisions require human approval. Audit records should include request ID, route and decision status."
        }
        for n,t in docs.items():(self.dir/n).write_text(t,encoding="utf-8")
    def _load(self):
        self.documents=[{"source":p.name,"text":p.read_text(encoding="utf-8")} for p in sorted(self.dir.glob("*.txt"))]
    def retrieve(self,query,k=3):
        q=self.vectorizer.transform([query]);scores=cosine_similarity(q,self.matrix)[0]
        out=[]
        for i in scores.argsort()[::-1][:k]:
            if scores[i]>0:out.append({"source":self.documents[i]["source"],"text":self.documents[i]["text"],"score":float(scores[i])})
        return out
