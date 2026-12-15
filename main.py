
import json
from pathlib import Path
from ollama import chat

MODEL = "qwen2.5:3b"

# STEP 1: Define the tool function
def get_product_price(product_name: str) -> str:
    """Look up a product's price in the local JSON database."""

    database_path = Path(__file__).parent / "products.json"

    with open(database_path, "r", encoding="utf-8") as file:
        products = json.load(file)

    product = products.get(product_name.lower().strip())

    if product:
        return json.dumps(product)

    return json.dumps({
        "error": f"Product '{product_name}' was not found."
    })


# STEP 2: Make the function available to the AI
tools = [get_product_price]

available_functions = {
    "get_product_price": get_product_price
}


# STEP 3: Send the user's question to the AI
def ask_ai(question: str) -> str:

    messages = [
        {
            "role": "system",
            "content": (
                "You are a product price assistant. "
                "Use get_product_price whenever the user asks "
                "about a product price. Never invent prices. "
                "If a product is missing, explain that it was not found."
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    # STEP 4: AI decides whether to call the tool
    for _ in range(5):
        response = chat(
            model=MODEL,
            messages=messages,
            tools=tools
        )

        messages.append(response.message)

        tool_calls = response.message.tool_calls or []

        # No more tool calls: return the final AI response
        if not tool_calls:
            return response.message.content

        # STEP 5: Execute the requested Python function
        for tool_call in tool_calls:

            function_name = tool_call.function.name
            arguments = tool_call.function.arguments

            function = available_functions.get(function_name)

            if function:
                result = function(**arguments)
            else:
                result = json.dumps({
                    "error": "Unknown function requested."
                })

            # STEP 6: Send the function result back to the AI
            messages.append({
                "role": "tool",
                "tool_name": function_name,
                "content": result
            })

    return "Maximum tool-call limit reached. Please try again."


# STEP 7: Display the final response
if __name__ == "__main__":

    print("AI Product Price Assistant (Ollama)")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            continue

        try:
            answer = ask_ai(question)
            print("\nAI:", answer)

        except Exception as error:
            print("\nError:", error)
            print("Check that Ollama is running and the model is installed.")
