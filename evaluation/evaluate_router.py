from app.router import route
TESTS=[
("Please review invoice INV-1 and payment amount.","FinanceAgent"),
("Customer has a refund complaint and support ticket.","SupportAgent"),
("This document requires compliance and privacy review.","ComplianceAgent"),
("Explain machine learning.","GeneralAgent"),
("Vendor tax invoice requires approval.","FinanceAgent"),
("Customer cannot login and opened a support ticket.","SupportAgent"),
("Potential GDPR privacy incident needs audit.","ComplianceAgent"),
("Explain what this system does.","GeneralAgent")]
correct=0
for text,expected in TESTS:
    actual=route(text).agent;ok=actual==expected;correct+=ok
    print(("OK" if ok else "FAIL"),expected,actual,text)
print("Router accuracy:",correct/len(TESTS))
