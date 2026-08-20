from app.service import MultiAgentService
s=MultiAgentService()
for typ,text in [("query","Review invoice INV-1001 for INR 150000."),("email","Customer complaint: I was charged twice and need a refund."),("json",'{"event":"privacy_incident","severity":"high"}')]:
    r=s.process(typ,text);print("\n","="*60);print(r)
