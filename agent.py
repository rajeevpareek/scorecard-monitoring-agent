import pandas as pd
from metrics import calculate_psi, find_largest_shifts
import anthropic

client = anthropic.Anthropic()

tools = [
    {
        "name": "calculate_psi",
        "description": "Calculate the overall PSI for the current scorecard. "
        "Use this when asked how much the population has shifted.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "find_largest_shifts",
        "description": "Find the top score bands that contribute most to PSI. "
        "Use this when asked to identify the largest shifts in the population.",
        "input_schema": {"type": "object", "properties": {"top_n": {"type": "integer"}}},
    }
]

messages = [
    {"role": "user", "content": "What is the overall PSI for the current scorecard?"}
]

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=4000,
    tools=tools,
    messages=messages,
)

if response.stop_reason == "tool_use":
    df = pd.read_csv("scorecard.csv")

    # keep Claude's request in the conversation
    messages.append({"role": "assistant", "content": response.content})

    # run each tool Claude asked for
    tool_results = []
    for block in response.content:
        if block.type == "tool_use":
            if block.name == "calculate_psi":
                result = calculate_psi(df)
            elif block.name == "find_largest_shifts":
                result = find_largest_shifts(df, top_n=block.input.get("top_n", 3))
            tool_results.append(
                {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": str(result),
                }
            )

    # send the results back and get the final answer
    messages.append({"role": "user", "content": tool_results})
    final = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=4000,
        tools=tools,
        messages=messages,
    )
    for block in final.content:
        if block.type == "text":
            print(block.text)