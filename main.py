from dotenv import load_dotenv

from app.agents import get_agent_executor
from app.schemas import parser


def main():
    load_dotenv()

    agent_executor = get_agent_executor()

    query = input("What can I help you research? ")
    raw_response = agent_executor.invoke({"query": query})

    try:
        output = raw_response.get("output")

        # Handle both string and structured outputs safely
        if isinstance(output, list):
            output_text = output[0]["text"]
        else:
            output_text = output

        structured_response = parser.parse(output_text)
        print(structured_response)

    except Exception as e:
        print("Error parsing response:", e)
        print("Raw Response:", raw_response)


if __name__ == "__main__":
    main()