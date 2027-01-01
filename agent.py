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

df = pd.read_csv("scorecard_breach.csv")

messages = [
    {
        "role": "user",
        "content": "Check my scorecard for population shift. If the PSI is 0.10 or above, investigate which score bands are driving it and say whether it needs escalation., "
                   "If it is below 0.10, stop there. Thresholds: below 0.10 is Green, 0.10 to 0.25 is Amber, above 0.25 is Red.",
    }
]

for step in range(10):
    # 1. Call Claude with the whole conversation so far
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=4000,
        tools=tools,
        messages=messages,
    )
    print(f"--- Step {step}: {response.stop_reason}")

    # 2. No tool requested: print the answer and stop
    if response.stop_reason != "tool_use":
        for block in response.content:
            if block.type == "text":
                print(block.text)
        break

    # 3. Keep Claude's request in the conversation
    messages.append({"role": "assistant", "content": response.content})

    # 4. Run every tool requested in this reply
    tool_results = []
    for block in response.content:
        if block.type == "tool_use":
            print(f"Tool use: {block.name} with input {block.input}")
            is_error = False
            try:
                if block.name == "calculate_psi":
                    result = calculate_psi(df)
                elif block.name == "find_largest_shifts":
                    result = find_largest_shifts(df, block.input.get("top_n", 3))
                else:
                    raise ValueError(f"Unknown tool: {block.name}")
            except Exception as e:
                result = f"Error: {e}"
                is_error = True
                print(f"Tool failed: {e}")

            tool_results.append(
                {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": str(result),
                    "is_error": is_error,
                }
            )

    # 5. Add the results, then go back to 1
    messages.append({"role": "user", "content": tool_results})