# Exercise # 3 Objective: Make a gate keeper agent and gate keeper guardrail. The gate keeper stopping students of other school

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
class SchoolEntryCheck(BaseModel):
    response: str
    isOtherSchoolStudent: bool  # True = block entry

######################## Sub-Agent ########################
gate_keeper_agent = Agent(
    name="Gate Keeper",
    instructions="""
You are a gate keeper at the school.
If the student is from another school, politely stop them from entering.
If they are from MaMa Baby Care school, allow them to enter.
""",
    output_type=SchoolEntryCheck
)

######################## Input Guardrail ########################
@input_guardrail
async def gate_keeper_guardrail(ctx, agent, input):
    result = await Runner.run(
        gate_keeper_agent,
        input,
        run_config=config
    )
    rich.print(result.final_output)

    return GuardrailFunctionOutput(
        output_info=result.final_output.response,
        tripwire_triggered=result.final_output.isOtherSchoolStudent  # True = stop
    )

######################## Main Agent ########################
student_agent = Agent(
    name="Student",
    instructions="You are a student trying to enter the school.",
    input_guardrails=[gate_keeper_guardrail]
)

######################## Main Runner ########################
async def main():
    with trace("Input_Guardrails_Exercise_3"):
     try:
        result = await Runner.run(
            student_agent,
           "I am from another school.",
            #"I am from MaMa Baby Care school.",
            run_config=config
        )
        print("yes Welcome! you are allowed to enter the school.")
     except InputGuardrailTripwireTriggered:
        print("No Sorry you are not allowed to enter the school,(other school student).")

######################## Run ########################
if __name__ == "__main__":
    asyncio.run(main())