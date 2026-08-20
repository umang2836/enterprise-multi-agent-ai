from .llm import generate
class BaseAgent:
    name="BaseAgent"
    def system(self):return f"You are {self.name}, a specialized enterprise workflow agent. Use supplied context for policy claims. Never invent facts. Return Summary, Assessment, Next action."
    def run(self,text,context,memory):
        prompt=f"User input:\n{text}\n\nEnterprise context:\n{context or 'None'}\n\nRecent memory:\n{memory or 'None'}"
        try:answer=generate(self.system(),prompt)
        except Exception:answer=None
        return answer or f"Summary: Request routed to {self.name}.\nAssessment: Review against retrieved policy.\nNext action: {'Use the retrieved policy and proceed.' if context else 'Human review is recommended because no matching policy was retrieved.'}"
class FinanceAgent(BaseAgent):name="FinanceAgent"
class SupportAgent(BaseAgent):name="SupportAgent"
class ComplianceAgent(BaseAgent):name="ComplianceAgent"
class GeneralAgent(BaseAgent):name="GeneralAgent"
