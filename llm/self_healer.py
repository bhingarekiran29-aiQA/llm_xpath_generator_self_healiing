import json
import re
from selenium.common.exceptions import NoSuchElementException
from llm.ollama_client import get_ollama_response
from llm.prompt_templates import SELF_HEAL_PROMPT


def extract_json(text: str) -> dict:
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("Invalid JSON from LLM")
    return json.loads(match.group())


def heal_xpath(driver, old_xpath: str) -> str:
    html = driver.page_source[:12000]  # token safety

    prompt = SELF_HEAL_PROMPT.format(
        old_xpath=old_xpath,
        html=html
    )

    response = get_ollama_response(prompt)
    healed = extract_json(response)

    return healed["new_xpath"]


def find_element_with_self_healing(driver, xpath: str):
    try:
        return driver.find_element("xpath", xpath)

    except NoSuchElementException:
        print(f"⚠️ XPath failed: {xpath}")
        print("🧠 Attempting self-healing...")

        new_xpath = heal_xpath(driver, xpath)

        print(f"✅ Healed XPath: {new_xpath}")
        return driver.find_element("xpath", new_xpath)
