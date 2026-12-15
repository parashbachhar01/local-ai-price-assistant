AI Product Price Lookup Tool (Ollama)

A simple Python project demonstrating how a locally running AI model can call a custom Python function to retrieve product prices from a local JSON database.

This project uses Ollama instead of a paid cloud API, so it does not require an OpenAI API key.

Technologies Used
Python
Ollama
Qwen 2.5 (3B)
JSON
Project Structure
text
ai-product-price-tool/
├── .venv/
├── main.py
├── products.json
├── requirements.txt
├── .gitignore
└── README.md

How the Tool-Use Loop Works

The application follows seven steps.

Step 1: Define the Tool

We create a Python function called get_product_price().

It reads the local products.json file, searches for the requested product, and returns its price.

Step 2: Register the Tool

We provide the Python function to Ollama using:

python
tools = [get_product_price]


This tells the AI which function it can request.

Step 3: Send the User's Question

The user enters a question, such as:

"What is the price of a laptop?"

The application sends the question to the locally running Qwen model.

Step 4: AI Requests a Tool Call

The AI understands that it needs product information and requests the get_product_price function.

Example arguments:

json
{
  "product_name": "laptop"
}


The model requests the function, but Python executes it.

Step 5: Execute the Python Function

Python reads the requested arguments and executes:

python
get_product_price("laptop")


The function searches the local JSON database and returns the product information.

Step 6: Return the Tool Result

Python sends the function result back to the AI as a tool message.

The model receives the actual product information and can use it to prepare an answer.

Step 7: Generate the Final Response

The AI generates a natural-language response using the returned information.

Example:

User: What is the price of a laptop?

AI: A laptop costs NPR 75,000.

Installation and Setup
1. Install Ollama

Download Ollama:

https://ollama.com/download

2. Download the AI model

Open your terminal and run:

bash
ollama pull qwen2.5:3b

3. Clone the repository
bash
git clone https://github.com/YOUR_USERNAME/ai-product-price-tool.git

cd ai-product-price-tool

4. Create a virtual environment
bash
python -m venv .venv


Activate it:

Windows:

powershell
.venv\Scripts\activate


macOS/Linux:

bash
source .venv/bin/activate

5. Install dependencies
bash
pip install -r requirements.txt

6. Run the application

Make sure Ollama is running, then execute:

bash
python main.py

Example Output
text
AI Product Price Assistant (Ollama)
Type 'exit' to quit.

You: What is the price of a laptop?

AI: A laptop costs NPR 75,000.

You: How much does a phone cost?

AI: A phone costs NPR 35,000.

You: What is the price of a camera?

AI: Sorry, the camera was not found in the product database.


Example responses are illustrative.

Key Learning Outcomes
Defining custom Python functions as AI tools.
Understanding function calling.
Passing function definitions to a local AI model.
Executing AI-requested functions.
Returning tool results to the model.
Implementing an AI tool-use loop.
Conclusion

This project demonstrates how an AI model can interact with external Python functions to retrieve real information.

Ollama allows the model to run locally without requiring paid OpenAI API calls.

The same architecture can be extended to databases, inventory systems, APIs, and other applications.

References
Ollama: https://ollama.com/
Ollama Tool Calling: https://docs.ollama.com/capabilities/tool-calling
Ollama Python SDK: https://github.com/ollama/ollama-python