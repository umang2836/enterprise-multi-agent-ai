import requests,streamlit as st
API="http://127.0.0.1:8000"
st.set_page_config(page_title="Enterprise Multi-Agent AI",layout="wide")
st.title("Enterprise Multi-Agent AI System")
st.caption("Routing • Specialized Agents • RAG • Shared Memory • Validation • Audit")
if "session_id" not in st.session_state:st.session_id=None
t1,t2=st.tabs(["Text / JSON / Email","PDF / File"])
with t1:
    typ=st.selectbox("Input type",["query","email","json"])
    content=st.text_area("Input",height=220)
    if st.button("Process Input",type="primary") and content.strip():
        try:
            r=requests.post(f"{API}/process",json={"input_type":typ,"content":content,"session_id":st.session_id,"metadata":{"ui":"streamlit"}},timeout=90);r.raise_for_status()
            d=r.json();st.session_state.session_id=d["session_id"]
            c1,c2,c3,c4=st.columns(4);c1.metric("Agent",d["agent"]);c2.metric("Intent",d["intent"]);c3.metric("Confidence",f"{d['confidence']:.1%}");c4.metric("Latency",f"{d['latency_ms']:.0f} ms")
            st.subheader("Response");st.write(d["response"]);st.write("Sources:",d["retrieved_sources"]);st.json(d["validation"])
        except Exception as e:st.error(f"API error: {e}")
with t2:
    up=st.file_uploader("Upload PDF, JSON, TXT or EML",type=["pdf","json","txt","eml"])
    if st.button("Process File",type="primary") and up:
        try:
            r=requests.post(f"{API}/process-file",files={"file":(up.name,up.getvalue(),up.type or "application/octet-stream")},data={"session_id":st.session_state.session_id or ""},timeout=120);r.raise_for_status()
            d=r.json();st.session_state.session_id=d["session_id"];st.metric("Agent",d["agent"]);st.metric("Confidence",f"{d['confidence']:.1%}");st.write(d["response"]);st.write("Sources:",d["retrieved_sources"])
        except Exception as e:st.error(f"API error: {e}")
if st.button("Clear Session Memory") and st.session_state.session_id:
    try:requests.delete(f"{API}/memory/{st.session_state.session_id}",timeout=10);st.session_state.session_id=None;st.success("Cleared")
    except Exception as e:st.error(str(e))
