# Enterprise Multi-Agent AI System — Full Upgrade

Accepts natural-language queries, emails, JSON and PDFs.

Pipeline:
Input normalization -> intent routing -> specialized agent -> local RAG -> shared memory
-> optional Together AI/Llama generation -> validation -> confidence -> human-review routing
-> audit logging -> FastAPI -> Streamlit.

Agents: FinanceAgent, SupportAgent, ComplianceAgent, GeneralAgent.

Run:
1. python -m venv .venv
2. activate the environment
3. pip install -r requirements.txt
4. copy .env.example to .env and add TOGETHER_API_KEY (optional)
5. uvicorn app.main:app --reload
6. streamlit run ui/streamlit_app.py

API docs: http://127.0.0.1:8000/docs

The local TF-IDF retriever is intentionally dependency-light. A production deployment can replace it
with embeddings + FAISS/Chroma/pgvector. Add authentication, PII controls, rate limiting,
observability, persistent memory and a larger labeled evaluation set before production use.
