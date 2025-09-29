# import ollama
# import pandas as pd

# df = pd.read_csv("data1.csv")
# csv_data = df.to_string()

# print("\t\t\t\t" + "Welcome to the Data Assistant!" + "\n\n\n")


# while True:
#     query = input("Enter your query: ")
#     if query.lower() in ["exit", "quit", "bye"]:
#         print("Exiting the program. Goodbye!")
#         break

#     response = ollama.chat(
#         model="llama2",
#         messages=[{"role": "system", "content": "You are a data assistant. Use the CSV data to answer."},
#                   {"role": "user", "content": f"Here is the CSV data:\n{csv_data}\n\nQuestion: {query}"}],
#     )

#     print("Llama2:", response["message"]["content"])


import ollama
import pandas as pd

df = pd.read_csv("data.csv")
csv_data = df.to_string()

print("="*60)
print("\t\t🤖 GPT 🤖")
print("\t\tYour Smart Data Assistant")
print("="*60)
print()

while True:
    query = input("Enter your query: ")
    if query.lower() in ["exit", "quit", "bye"]:
        print("🤖 GPT 🤖: Exiting the program. Goodbye!")
        break

    response = ollama.chat(
        model="llama2",
        messages=[{"role": "system", "content": "You are GPT, a helpful and smart data assistant. Use the CSV data to answer user questions accurately."},
                  {"role": "user", "content": f"Here is the CSV data:\n{csv_data}\n\nQuestion: {query}"}],
    )

    print("🤖 GPT 🤖:", response["message"]["content"])
    print("-" * 50)