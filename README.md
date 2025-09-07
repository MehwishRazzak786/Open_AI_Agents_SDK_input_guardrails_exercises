# 🚀 OpenAI SDK Agents - Input Guardrails Exercises

This repository contains **3 practical exercises** built with the [OpenAI Agents SDK](https://github.com/openai) framework, focusing on **input guardrails** and **tripwire handling**.  
The project demonstrates how to design agents that **block, restrict, or allow inputs** based on specific rules.

---

## 📌 Features
- ✅ Uses `uv` for installation and running the project  
- ✅ Demonstrates `InputGuardrailTripwireTriggered` exception handling  
- ✅ Covers real-world scenarios:
  - Class timing change requests
  - AC temperature control by a father
  - Gatekeeper restricting school entry

---

## 📂 Exercises Overview

### 1️⃣ Class Timing Change Guardrail
- **Objective**: Block students from changing class timings outside 9:00 AM – 5:00 PM.  
- **Outcome**: If timings are invalid → `InputGuardrailTripwireTriggered`.

### 2️⃣ Father & AC Guardrail
- **Objective**: Father prevents AC from being set below 26°C.  
- **Outcome**: Child blocked from running AC at 20°C but allowed at 26°C or above.

### 3️⃣ Gate Keeper Guardrail
- **Objective**: Gatekeeper allows only "MaMa Baby Care" school students.  
- **Outcome**: Other school students are blocked.

---

## ⚙️ Installation & Setup

1. Clone the repository:
   ```bash
   git clone  https://github.com/MehwishRazzak786/Open_AI_Agents_SDK_input_guardrails_exercises.git
   
   2.Install dependencies with uv:
   uv sync
   
   3.Create a .env file with your GEMINI API Key:
   OPENAI_API_KEY=your_api_key_here

## ▶️ Running the Exercises

Run each file individually:

     uv run exercise-1.py
     uv run exercise-2.py
     uv run exercise-3.py

## 🛠️ Tech Stack

* Python 3.10+

* OpenAI SDK Agents Framework

* uv
 (for dependency management)

* Pydantic (for output models)

* Rich (for better console logging)

## 📖 Learning Outcome

* Through these exercises, you will learn:

* How to design agents with guardrails

* How to implement tripwire logic

* How to handle restricted inputs gracefully     

