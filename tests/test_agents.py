
from enterprise_agents.agents.sales_agent import SalesAgent
from enterprise_agents.agents.support_agent import SupportAgent
from enterprise_agents.agents.analyst_agent import AnalystAgent

def test_sales_agent():
    a = SalesAgent()
    out = a.run("find account acme")
    assert "crm" in out

def test_support_agent():
    a = SupportAgent()
    out = a.run("triage ticket")
    assert "issues" in out

def test_analyst_agent():
    a = AnalystAgent()
    out = a.run("summarize revenue")
    assert "bi" in out
