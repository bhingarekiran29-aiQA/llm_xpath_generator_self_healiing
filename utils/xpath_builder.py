def build_xpath(el):
    tag = el["tag"]

    if el.get("id"):
        return f"//{tag}[@id='{el['id']}']"

    if el.get("name"):
        return f"//{tag}[@name='{el['name']}']"

    if el.get("aria_label"):
        return f"//{tag}[@aria-label='{el['aria_label']}']"

    if el.get("text"):
        return f"//{tag}[contains(normalize-space(), '{el['text']}')]"

    if el.get("class"):
        cls = el["class"].split()[0]
        return f"//{tag}[contains(@class, '{cls}')]"

    return f"//{tag}"
