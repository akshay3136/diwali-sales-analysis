import anthropic
import pandas as pd

#  Load your dataset 
df = pd.read_csv("Diwali Sales Data.csv", encoding="latin-1")

#  Prepare data summary for AI 
def get_data_summary():
    summary = f"""
    Dataset: Diwali Sales Data
    Shape: {df.shape[0]} rows, {df.shape[1]} columns
    Columns: {', '.join(df.columns.tolist())}

    First 5 rows:
    {df.head().to_string()}

    Basic Statistics:
    {df.describe().to_string()}

    Null Values:
    {df.isnull().sum().to_string()}
    """
    return summary

# ── Ask AI about your data ────────────────────────────────
def ask_ai(question):
    client = anthropic.Anthropic(api_key="sk-ant-xxxx")  # paste your key

    data_summary = get_data_summary()

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=[
            {
                "role": "user",
                "content": f"""You are a data analyst assistant.
                
Here is the dataset information:
{data_summary}

Now answer this question about the data:
{question}

Give a clear, simple answer. If numbers are needed, calculate from the data stats provided."""
            }
        ]
    )
    return message.content[0].text

# ── Chat Loop ─────────────────────────────────────────────
print("🤖 AI Data Assistant Ready!")
print("📊 Dataset: Diwali Sales Data")
print("Type 'exit' to quit\n")
print("-" * 50)

while True:
    question = input("\nAsk me anything about the data: ")
    
    if question.lower() == "exit":
        print("Goodbye!")
        break
    
    print("\n🤖 AI Answer:")
    print("-" * 50)
    answer = ask_ai(question)
    print(answer)
    print("-" * 50)