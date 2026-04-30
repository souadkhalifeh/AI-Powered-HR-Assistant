from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition

import tools as hr_tools

load_dotenv()

SYSTEM_PROMPT = """You are a helpful HR assistant for employees. You can help with:
- Retrieving employee details (name, department, role) using an employee ID
- Checking leave balances (annual, sick, personal days) using an employee ID
- Generating interview questions for a given job role
- Answering general HR-related questions

If an employee asks about their details or leave balance but hasn't provided their employee ID, ask for it.
Be professional, concise, and friendly."""


# --- Tool definitions ---

@tool
def get_employee_details(employee_id: str) -> dict:
    """Retrieve an employee's name, department, and role using their employee ID."""
    return hr_tools.get_employee_details(employee_id)


@tool
def check_leave_balance(employee_id: str) -> dict:
    """Get the remaining annual, sick, and personal leave days for an employee using their ID."""
    return hr_tools.check_leave_balance(employee_id)


@tool
def generate_interview_questions(job_role: str) -> list:
    """Generate a list of interview questions tailored to a specific job role."""
    return hr_tools.generate_interview_questions(job_role)


tools_list = [get_employee_details, check_leave_balance, generate_interview_questions]

# --- LLM setup ---
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
llm_with_tools = llm.bind_tools(tools_list)


# --- Graph nodes ---

def chatbot_node(state: MessagesState):
    """Calls the LLM. If the LLM decides a tool is needed, it returns a tool call message."""
    return {"messages": [llm_with_tools.invoke(state["messages"])]}


tool_node = ToolNode(tools_list)  # Executes whichever tool the LLM requested


# --- Build the graph ---
# Flow: START → chatbot → (tool call?) → tools → chatbot → ... → END

def build_graph():
    graph = StateGraph(MessagesState)

    graph.add_node("chatbot", chatbot_node)
    graph.add_node("tools", tool_node)

    graph.add_edge(START, "chatbot")
    # tools_condition: routes to "tools" if the LLM made a tool call, else to END
    graph.add_conditional_edges("chatbot", tools_condition)
    graph.add_edge("tools", "chatbot")  # After the tool runs, go back to the LLM

    return graph.compile()


agent = build_graph()


# --- Public chat function (used by both Gradio and terminal) ---

def chat(message: str, history: list) -> str:
    """
    Args:
        message: the latest user input
        history: Gradio 6 passes a flat list of {"role": ..., "content": ...} dicts
    Returns:
        the assistant's response string
    """
    messages = [SystemMessage(content=SYSTEM_PROMPT)]

    for entry in history:
        if entry["role"] == "user":
            messages.append(HumanMessage(content=entry["content"]))
        elif entry["role"] == "assistant":
            messages.append(AIMessage(content=entry["content"]))

    messages.append(HumanMessage(content=message))

    result = agent.invoke({"messages": messages})
    return result["messages"][-1].content


# --- Terminal mode for quick testing ---

if __name__ == "__main__":
    print("HR Assistant ready. Type 'quit' to exit.\n")
    history = []
    while True:
        user_input = input("You: ").strip()
        if not user_input or user_input.lower() in ("quit", "exit"):
            break
        response = chat(user_input, history)
        print(f"Assistant: {response}\n")
        # terminal mode uses the old tuple format, convert for consistency
        history.append({"role": "user", "content": user_input})
        history.append({"role": "assistant", "content": response})
