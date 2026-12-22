from typing import Literal

import anthropic
import pandas as pd
from pydantic import BaseModel, ValidationError

class MonitoringSummary(BaseModel):
    scorecard_name: str
    overall_status: Literal["Green", "Amber", "Red"]
    bands_of_concern: list[str]
    key_observations: list[str]
    recommended_actions: str

df = pd.read_csv("scorecard.csv")
table = df.to_string(index=False)

client = anthropic.Anthropic()

passed = 0

for i in range(10):
    try:
        response = client.messages.parse(
            model="claude-haiku-5-5",
            max_tokens=4000,
            system="""You are a credit risk analyst who reviews scorecard monitoring data.
    Set overall_status using PSI only:
    - Green: PSI below 0.10
    - Amber: PSI from 0.10 to 0.25
    - Red: PSI above 0.25""",
            messages=[
                {"role": "user", "content": f"Scorecard: Retail Application Scorecard\n\n{table}\n\nSummarise the population shift."
                }
            ],
            output_format=MonitoringSummary,

        )

        summary = response.parsed_output
        #print(summary.model_dump_json(indent=2))
        passed += 1
        print(f"Run {i + 1}: {summary.overall_status}")
    except ValidationError:
        print(f"Run {i + 1}: failed")
print(f"Passed: {passed} out of 10")

