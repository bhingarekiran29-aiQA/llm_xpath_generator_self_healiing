SELF_HEAL_PROMPT = """
You are an expert Selenium automation engineer.

The following XPath stopped working.

Old XPath:
{old_xpath}

HTML DOM:
{html}

Rules:
- Prefer id, name, aria-label, visible text
- Avoid index-based XPath
- Return ONLY JSON
- JSON format:
      {{
        "new_xpath": "<xpath>"
      }}
"""
