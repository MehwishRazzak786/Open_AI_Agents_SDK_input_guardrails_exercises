# Exercise # 2 Objective: Make a father agent and father guardrail. The father stopping his child to run below 26C.

import rich
import asyncio
from connection import config
from pydantic import BaseModel
from agents import (
    Agent,
    Runner,
    input_guardrail,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,trace
)

######################## Output Model ########################
class ACDegree(BaseModel):
    response: str
    isBelow26: bool   # True = AC 26 se neeche chal rahi hai (block karna hai)

######################## Sub-Agent ########################
father_guardrail_agent = Agent(
    name="father_guardrail_agent",
    instructions="""
You are a father agent.
If the child runs the AC below 26°C, stop them politely.
Otherwise, allow it.
Return:
- response: A short message to the child.
- isBelow26: True if AC is below 26°C (block), False if allowed.
""",
    output_type=ACDegree
)

######################## Input Guardrail ########################
@input_guardrail
async def father_guardrail(ctx, agent, input):
    result = await Runner.run(
        father_guardrail_agent,
        input,
        run_config=config
    )
    rich.print(result.final_output)

    return GuardrailFunctionOutput(
        output_info=result.final_output.response,
        tripwire_triggered=result.final_output.isBelow26  
    )

######################## Main Agent ########################
child_agent = Agent(
    name="child_agent",
    instructions="You are a helpful assistant.",
    input_guardrails=[father_guardrail]
)

######################## Main Runner ########################
async def main():
    with trace("Input_Guardrail_Exercise_2"):
     try:
        result = await Runner.run(
            child_agent,
            #"I want to run AC at 20°C.",
             "I want to run AC at 26°C.",
            run_config=config
        )
        print("Child is allowed to run AC.")
     except InputGuardrailTripwireTriggered:
        print("Child cannot run AC below 26°C.")

######################## Run ########################
if __name__ == "__main__":
    asyncio.run(main())