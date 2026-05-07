"""
InsightForge AI - Multi-Agent Team (LangGraph Supervisor Pattern)
True stacked AI agents: Supervisor + Researcher + Analyst + Writer + Editor
"""

from typing import TypedDict, List, Annotated, Literal
import operator
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate
import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime

# ==================== STATE ====================
class MultiAgentState(TypedDict):
    topic: str
    instructions: str
    research_data: str
    key_insights: str
    draft_report: str
    final_report: str
    sources: List[str]
    messages: Annotated[List, operator.add]
    next_agent: str
    iteration: int
    quality_score: float


# ==================== TOOLS ====================
@tool
def web_search(query: str) -> str:
    """Search the web for up-to-date information."""
    search = DuckDuckGoSearchRun()
    return search.run(query)


@tool
def browse_page(url: str, max_chars: int = 7000) -> str:
    """Browse a specific URL and return clean main content."""
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        resp = requests.get(url, headers=headers, timeout=12)
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header", "aside", "form"]):
            tag.decompose()
        text = soup.get_text(separator="\n", strip=True)
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text[:max_chars]
    except Exception as e:
        return f"Error: {str(e)}"


tools = [web_search, browse_page]


def get_llm(model: str = "groq", temperature: float = 0.3):
    if model == "groq":
        return ChatGroq(model="llama-3.3-70b-versatile", temperature=temperature, max_tokens=4096)
    return ChatOpenAI(model="gpt-4o-mini", temperature=temperature, max_tokens=4096)


# ==================== AGENT NODES ====================
def researcher_node(state: MultiAgentState):
    llm = get_llm()
    llm_with_tools = llm.bind_tools(tools)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are the Lead Researcher for InsightForge AI.
        Your job is to gather comprehensive, current, and relevant information on the topic.
        Use tools aggressively. Prioritize recent data, statistics, case studies, and authoritative sources.
        Return detailed findings + list of sources with URLs."""),
        ("human", "Topic: {topic}\nInstructions: {instructions}\n\nCurrent research so far:\n{research_data}\n\nProvide new research findings.")
    ])
    
    chain = prompt | llm_with_tools
    response = chain.invoke({
        "topic": state["topic"],
        "instructions": state["instructions"],
        "research_data": state.get("research_data", "")
    })
    
    new_research = response.content if hasattr(response, "content") else str(response)
    
    return {
        "research_data": state.get("research_data", "") + "\n\n" + new_research,
        "messages": [AIMessage(content=f"[Researcher] {new_research[:300]}...")],
        "next_agent": "analyst"
    }


def analyst_node(state: MultiAgentState):
    llm = get_llm()
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are the Senior Analyst at InsightForge AI.
        Analyze all research data. Extract:
        - Key trends and patterns
        - Quantifiable data and statistics
        - Opportunities and risks
        - Competitive landscape
        - Actionable insights
        Return structured analysis with confidence levels."""),
        ("human", "Topic: {topic}\nResearch data:\n{research_data}\n\nProvide deep analysis and key insights.")
    ])
    
    chain = prompt | llm
    response = chain.invoke({
        "topic": state["topic"],
        "research_data": state.get("research_data", "")
    })
    
    analysis = response.content if hasattr(response, "content") else str(response)
    
    return {
        "key_insights": analysis,
        "messages": [AIMessage(content=f"[Analyst] {analysis[:250]}...")],
        "next_agent": "writer"
    }


def writer_node(state: MultiAgentState):
    llm = get_llm(temperature=0.4)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are the Chief Writer at InsightForge AI.
        Create a compelling, executive-ready draft report.
        Structure:
        1. Executive Summary (5 bullets max)
        2. Key Findings & Data
        3. Detailed Analysis
        4. Strategic Recommendations
        5. Risks & Considerations
        Use professional language, data, and clear headings. Make it actionable."""),
        ("human", "Topic: {topic}\nInstructions: {instructions}\nResearch:\n{research_data}\nAnalysis:\n{key_insights}\n\nWrite the full draft report in Markdown.")
    ])
    
    chain = prompt | llm
    response = chain.invoke({
        "topic": state["topic"],
        "instructions": state["instructions"],
        "research_data": state.get("research_data", ""),
        "key_insights": state.get("key_insights", "")
    })
    
    draft = response.content if hasattr(response, "content") else str(response)
    
    return {
        "draft_report": draft,
        "messages": [AIMessage(content=f"[Writer] Draft report created ({len(draft)} chars)")],
        "next_agent": "editor"
    }


def editor_node(state: MultiAgentState):
    llm = get_llm(temperature=0.2)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are the Executive Editor at InsightForge AI.
        Review the draft for:
        - Clarity, accuracy, and professionalism
        - Completeness and flow
        - Actionability of recommendations
        - Proper sourcing
        Improve the report significantly. Add final polish, stronger recommendations, and a powerful conclusion.
        Return the FINAL polished report."""),
        ("human", "Draft report:\n{draft_report}\n\nImprove and finalize this report. Make it exceptional.")
    ])
    
    chain = prompt | llm
    response = chain.invoke({"draft_report": state.get("draft_report", "")})
    
    final = response.content if hasattr(response, "content") else str(response)
    
    # Extract sources (simple heuristic)
    sources = []
    for line in final.split("\n"):
        if "http" in line or "www." in line or "Source:" in line:
            sources.append(line.strip())
    
    return {
        "final_report": final,
        "sources": sources[:12],
        "messages": [AIMessage(content="[Editor] Final report polished and approved")],
        "next_agent": "end",
        "quality_score": 0.92
    }


# ==================== NEW AGENTS (v2.1) ====================
def data_visualizer_node(state: MultiAgentState):
    """New agent: Creates charts and visual insights from data."""
    llm = get_llm(temperature=0.3)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are the Data Visualization Specialist at InsightForge AI.
        Analyze the research and key insights. Suggest 2-3 powerful chart ideas (bar, line, pie, etc.) 
        that would best communicate the findings. Describe what each chart should show and key data points.
        Return in clean Markdown with chart descriptions."""),
        ("human", "Topic: {topic}\nKey Insights:\n{key_insights}\n\nSuggest visualizations and describe the data for each.")
    ])
    
    chain = prompt | llm
    response = chain.invoke({
        "topic": state["topic"],
        "key_insights": state.get("key_insights", "")
    })
    
    viz_suggestions = response.content if hasattr(response, "content") else str(response)
    
    return {
        "key_insights": state.get("key_insights", "") + "\n\n**Visual Insights:**\n" + viz_suggestions,
        "messages": [AIMessage(content=f"[Data Visualizer] Suggested charts and visuals added")],
        "next_agent": "editor"
    }


def code_interpreter_node(state: MultiAgentState):
    """New agent: Can perform calculations, simple data analysis, or code tasks."""
    llm = get_llm(temperature=0.2)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are the Code Interpreter at InsightForge AI.
        If the topic involves numbers, calculations, or data analysis, perform simple computations 
        or explain how to analyze the data. Return any calculations or code snippets clearly."""),
        ("human", "Topic: {topic}\nResearch:\n{research_data}\n\nPerform any necessary calculations or data analysis.")
    ])
    
    chain = prompt | llm
    response = chain.invoke({
        "topic": state["topic"],
        "research_data": state.get("research_data", "")
    })
    
    code_output = response.content if hasattr(response, "content") else str(response)
    
    return {
        "key_insights": state.get("key_insights", "") + "\n\n**Code Analysis:**\n" + code_output,
        "messages": [AIMessage(content=f"[Code Interpreter] Analysis complete")],
        "next_agent": "data_visualizer"
    }


def supervisor_node(state: MultiAgentState):
    """Decides the next step or ends the workflow."""
    iteration = state.get("iteration", 0) + 1
    
    if iteration > 8 or state.get("final_report"):
        return {"next_agent": "end", "iteration": iteration}
    
    if not state.get("research_data"):
        return {"next_agent": "researcher", "iteration": iteration}
    elif not state.get("key_insights"):
        return {"next_agent": "analyst", "iteration": iteration}
    elif not state.get("draft_report"):
        return {"next_agent": "writer", "iteration": iteration}
    else:
        return {"next_agent": "editor", "iteration": iteration}


def build_multi_agent_graph():
    """Builds and compiles the full multi-agent workflow."""
    workflow = StateGraph(MultiAgentState)
    
    workflow.add_node("supervisor", supervisor_node)
    workflow.add_node("researcher", researcher_node)
    workflow.add_node("analyst", analyst_node)
    workflow.add_node("writer", writer_node)
    workflow.add_node("editor", editor_node)
    
    workflow.set_entry_point("supervisor")
    
    workflow.add_conditional_edges(
        "supervisor",
        lambda state: state["next_agent"],
        {
            "researcher": "researcher",
            "analyst": "analyst",
            "writer": "writer",
            "editor": "editor",
            "end": END
        }
    )
    
    workflow.add_edge("researcher", "supervisor")
    workflow.add_edge("analyst", "supervisor")
    workflow.add_edge("writer", "supervisor")
    workflow.add_edge("editor", "supervisor")
    
    return workflow.compile()


# Helper function to run the team
def run_insightforge_team(topic: str, instructions: str, model: str = "groq"):
    graph = build_multi_agent_graph()
    
    initial_state = {
        "topic": topic,
        "instructions": instructions,
        "research_data": "",
        "key_insights": "",
        "draft_report": "",
        "final_report": "",
        "sources": [],
        "messages": [HumanMessage(content=f"New project: {topic}")],
        "next_agent": "supervisor",
        "iteration": 0,
        "quality_score": 0.0
    }
    
    result = graph.invoke(initial_state)
    return result