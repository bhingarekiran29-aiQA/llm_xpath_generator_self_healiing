def serialize_element(el, driver):
    return {
        "tag": el.tag_name,
        "id": el.get_attribute("id"),
        "name": el.get_attribute("name"),
        "class": el.get_attribute("class"),
        "aria_label": el.get_attribute("aria-label"),
        "role": el.get_attribute("role"),
        "type": el.get_attribute("type"),
        "text": el.text.strip()[:50]
    }
