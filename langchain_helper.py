from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

load_dotenv()  # Reads GROQ_API_KEY from .env

def generate_pet_names(pet_type: str, color: str) -> str:
    """
    Generate 5 pet names based on the pet type and color, along with a one-line reason for each name.

    Args:
        pet_type (str): The type of pet (e.g., "cat", "dog").
        color (str): The color of the pet (e.g., "white", "black").

    Returns:
        str: A string containing 5 suggested names and reasons.
    """


    # 1. Define a reusable chat prompt template with input variables
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a concise, practical Python and LangChain tutor."),
        ("human", "Suggest 5 {color} {pet_type} names and give a one-line reason for each."),
    ])

    # 2. Initialize ChatGroq
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.6,
    )

    # 3. Compose the chain using the pipe (|) operator (LCEL) and extract plain text
    pet_name_chain = prompt | llm | StrOutputParser()

    # 4. Invoke with dictionary inputs
    result = pet_name_chain.invoke({
        "pet_type": pet_type,
        "color": color,
    })

    return result

if __name__ == "__main__":
    # Example usage
    pet_type = "cat"
    color = "white"
    names = generate_pet_names(pet_type, color)
    print(names)
