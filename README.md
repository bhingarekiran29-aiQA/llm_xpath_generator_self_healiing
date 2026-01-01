🧠 AI-Powered Selenium Automation Framework (Pytest + Ollama)

A modern pytest + Selenium automation framework that combines deterministic XPath generation with LLM-based self-healing locators using Ollama (local LLMs).

This framework is designed to reduce flaky tests, minimize maintenance, and demonstrate real-world AI usage in QA automation.

🚀 Key Features

✅ Pytest + Selenium UI automation
✅ Automatic XPath generation on page navigation
✅ Visible-element based locator strategy
✅ LLM-based self-healing for broken locators
✅ Local LLM execution using Ollama (no data leakage)
✅ Deterministic-first, AI-fallback design
✅ Token-safe, timeout-protected LLM calls

🏗️ High-Level Architecture
Page Navigation
 ↓
Detect visible elements (Selenium)
 ↓
Generate stable XPaths (rule-based)
 ↓
Run tests using generated locators
 ↓
If locator breaks
   ↓
LLM-based self-healing (Ollama)
   ↓
Validate healed XPath
   ↓
Continue test


💡 AI is used only when traditional automation fails, not as a replacement for best practices.

📁 Project Structure
├── tests/
│   ├── test_google_home.py
│   └── test_self_healing.py
│
├── pages/
│   └── base_page.py
│
├── llm/
│   ├── ollama_client.py
│   ├── self_healer.py
│   ├── prompt_templates.py
│
├── xpath/
│   ├── visible_elements.py
│   ├── serialize_element.py
│   └── xpath_builder.py
│
├── utils/
│   └── config.py
│
├── pytest.ini
└── README.md

⚙️ How It Works (Step by Step)
1️⃣ Page Navigation
When a page is opened using Selenium:
driver.get(url)
The framework immediately scans the DOM.

2️⃣ Visible Element Detection (visible_elements.py)
Only elements visible to the user are considered:
Ignores hidden elements
Ignores scripts & styles
Focuses on interactable UI components
This avoids noise and flaky locators.

3️⃣ Element Serialization (serialize_element.py)
Each visible Selenium element is converted into a lightweight dictionary:
{
  "tag": "input",
  "id": "searchBox",
  "name": "q",
  "aria_label": "Search",
  "text": ""
}


Why?
Selenium objects cannot be sent to LLMs
Keeps prompts small and structured
Improves reasoning accuracy

4️⃣ Deterministic XPath Generation (xpath_builder.py)
XPaths are generated using stable rules:
Priority order:
id
name
aria-label
visible text

semantic attributes
❌ Index-based XPaths are avoided
❌ AI is NOT used here

5️⃣ Test Execution (Pytest)
Tests use generated XPaths normally:
element = page.find(xpath)
If the element is found → test continues.

6️⃣ LLM-Based Self-Healing (Fallback Only)
If Selenium fails with NoSuchElementException:
Capture only visible DOM context
Send:
Broken XPath
Visible element attributes
Ask the LLM to suggest a new XPath
Validate the healed XPath using Selenium
Continue test execution

🤖 Why Ollama?
Runs locally
No DOM data leaves the machine
Fast and predictable
Works offline
Ideal for CI/CD environments

Recommended model:
ollama pull phi3

🛡️ Stability & Safety Controls
To ensure tests never hang or behave unpredictably:

⏱️ LLM call timeouts
🔢 Token limits
🔁 Single healing attempt per failure

❌ Fail-fast if healing fails
✅ Selenium validation of all healed locators

AI is never blindly trusted.

🧪 Example: Self-Healing Test
def test_self_healing_demo(driver):
    page = BasePage(driver)
    page.open_url()

    broken_xpath = "//button[@id='submit-old']"
    element = page.find(broken_xpath)

    assert element.is_displayed()

Runtime Output
⚠️ XPath failed
🧠 Attempting self-healing...
✅ Healed XPath: //button[@id='submit']
🧠 Design Philosophy

Selenium handles stability
Rules handle predictability
AI handles uncertainty

⚠️ Limitations
Self-healing is not guaranteed
Critical flows should still use reviewed locators
LLM healing is capped and controlled to avoid flakiness

🚀 Future Enhancements
Auto-persist healed locators
Confidence scoring for healed XPaths
Allure reporting with before/after locators
Visual comparison support
AI-generated test steps

🏆 Why This Framework Matters
✔️ Reduces test maintenance
✔️ Handles UI changes gracefully
✔️ Demonstrates real AI usage in QA
✔️ Interview-ready, production-oriented design

📌 Final Note

This framework is not about replacing automation engineers with AI.
It’s about augmenting automation where traditional tools struggle.