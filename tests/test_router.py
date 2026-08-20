from app.router import route
def test_finance():assert route("review invoice payment").agent=="FinanceAgent"
def test_support():assert route("customer support complaint").agent=="SupportAgent"
def test_compliance():assert route("privacy compliance audit").agent=="ComplianceAgent"
def test_general():assert route("explain machine learning").agent=="GeneralAgent"
