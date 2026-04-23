from langchain_core.prompts import ChatPromptTemplate
from app.schemas import parser


def get_prompt():
    return ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
                You are a research assistant that will help generate a research paper.
                Answer the user query and use necessary tools.
                Always return ONLY the structured output in the specified format.
                Do not add any extra explanation outside the format.

                {format_instructions}
                """,
            ),
            ("placeholder", "{chat_history}"),
            ("human", "{query}"),
            ("placeholder", "{agent_scratchpad}"),
        ]
    ).partial(format_instructions=parser.get_format_instructions())