from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.tools import tool
##from langgraph.prebuilt import create_react_agent
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()  # looks for .env file so we can use it

@tool
def calculator(a: float, b:float) -> str:
    """Useful for performing basic arithmeric calculations with numbers""" #dock string so agent knows when to use this tool
    print("calculator tool has been called")
    return f"The sum of {a} and {b} is {a + b}"
def main():
    model = ChatOpenAI(temperature=0)

    tools = []
    agent_executor = create_agent(model, tools)

    print("Welcome! Im your AI assistant. Type 'quit' to exit.")
    print("You can ask me to perform calculations or chat with me.")

    while True:
        user_input = input("You: ").strip()  # " hello " -> "hello"

        if user_input == "quit":
            break

        print("\nAssistant: ", end="")
        for chunk in agent_executor.stream(
                {"messages": [HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(message.content, end="")
                print()


if __name__ == "__main__":
    main()
