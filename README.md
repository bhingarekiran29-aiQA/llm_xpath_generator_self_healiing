# Pytest Selenium Automation Framework

## Tech Stack
- Python
- Pytest
- Selenium
- WebDriver Manager

## How to Run
1. Install dependencies
   pip install -r requirements.txt

2. Run all tests
   pytest

3. Run smoke tests
   pytest -m smoke

“We don’t use LLMs to enumerate DOM elements because they are non-deterministic. Instead, Selenium handles visibility and enumeration, while the LLM is used selectively for refinement, self-healing, and code generation.”

## LLM is used as self healing
Test
 ↓
Find element using stored XPath
 ↓
❌ NoSuchElementException
 ↓
Capture current DOM + old XPath
 ↓
LLM suggests alternative XPath
 ↓
Validate new XPath
 ↓
Update locator + continue test

We use LLMs only when deterministic logic fails. The LLM acts as a fallback system for locator healing by reasoning over DOM changes.