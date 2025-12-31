import os
import json
from utils.visible_elements import get_visible_elements
from utils.element_serializer import serialize_element
from utils.xpath_builder import build_xpath

OUTPUT_DIR = "output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "visible_xpaths.json")


def generate_visible_xpaths(driver):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    elements = get_visible_elements(driver)
    result = {}

    for index, el in enumerate(elements):
        meta = serialize_element(el, driver)
        xpath = build_xpath(meta)

        key = f"{meta['tag']}_{index}"
        result[key] = xpath

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    return result
