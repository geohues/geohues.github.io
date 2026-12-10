import html
import json
import re
import sys
from pathlib import Path


def braced_command(text, command):
    marker = f"\\{command}"
    start = text.find(marker)
    if start == -1:
        return None

    brace = text.find("{", start)
    if brace == -1:
        return None

    depth = 0
    inner_start = brace + 1
    for index in range(brace, len(text)):
        if text[index] == "{" and text[index - 1] != "\\":
            depth += 1
        elif text[index] == "}" and text[index - 1] != "\\":
            depth -= 1
            if depth == 0:
                return text[inner_start:index]
    return None


def replace_nested_command(text, command, opening, closing):
    pattern = re.compile(rf"\\{command}\s*\{{([^{{}}]*)\}}")
    previous = None
    while previous != text:
        previous = text
        text = pattern.sub(lambda match: f"{opening}{html.escape(match.group(1))}{closing}", text)
    return text


def convert_href(text):
    marker = "\\href"
    offset = 0
    output = []

    while True:
        start = text.find(marker, offset)
        if start == -1:
            output.append(text[offset:].strip())
            break

        output.append(text[offset:start].strip())

        url_brace = text.find("{", start)
        if url_brace == -1:
            output.append(text[start:].strip())
            break

        depth = 0
        url_end = None
        for index in range(url_brace, len(text)):
            if text[index] == "{" and text[index - 1] != "\\":
                depth += 1
            elif text[index] == "}" and text[index - 1] != "\\":
                depth -= 1
                if depth == 0:
                    url_end = index
                    break

        if url_end is None:
            output.append(text[start:].strip())
            break

        label_brace = text.find("{", url_end)
        if label_brace == -1:
            output.append(text[start:].strip())
            break

        depth = 0
        label_end = None
        for index in range(label_brace, len(text)):
            if text[index] == "{" and text[index - 1] != "\\":
                depth += 1
            elif text[index] == "}" and text[index - 1] != "\\":
                depth -= 1
                if depth == 0:
                    label_end = index
                    break

        if label_end is None:
            output.append(text[start:].strip())
            break

        url = text[url_brace + 1:url_end].strip()
        label = text[label_brace + 1:label_end].strip()
        label = replace_nested_command(label, "textit", "<em>", "</em>")
        label = replace_nested_command(label, "emph", "<em>", "</em>")
        output.append(f'<a href="{html.escape(url, quote=True)}">{label}</a>')
        offset = label_end + 1

    return " ".join(part for part in output if part)


def latex_to_html(text):
    text = convert_href(text)
    text = replace_nested_command(text, "textbf", "<strong>", "</strong>")
    text = replace_nested_command(text, "textit", "<em>", "</em>")
    text = replace_nested_command(text, "emph", "<em>", "</em>")
    text = replace_nested_command(text, "underline", "<u>", "</u>")

    text = re.sub(r"\\&", "&amp;", text)
    text = re.sub(r"\\([%&#_$])", r"\1", text)
    text = re.sub(r"\$\^\{[^}]+\}\$", "", text)
    text = re.sub(r"\\[A-Za-z]+(?:\[[^]]*\])?", "", text)
    text = re.sub(r"\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def peer_reviewed_section(text):
    section = re.search(
        r"\\section\{Publications \(peer-reviewed\).*?\\begin\{enumerate\}(.*?)\\end\{enumerate\}",
        text,
        re.DOTALL,
    )
    if not section:
        raise ValueError(
            "Could not find the peer-reviewed publication section in the LaTeX CV"
        )
    return section.group(1)


def parse_publications(source_path):
    cv_text = source_path.read_text(encoding="utf-8")
    section_text = peer_reviewed_section(cv_text)

    item_matches = list(re.finditer(r"\\item\b", section_text))
    publications = []

    for index, match in enumerate(item_matches):
        end = item_matches[index + 1].start() if index + 1 < len(item_matches) else len(section_text)
        item = section_text[match.end():end]
        item = re.sub(r"(?m)^\s*%.*$", "", item)
        item = re.sub(r"\s+", " ", item).strip()
        if not item:
            continue

        href = re.search(r"\\href\s*\{([^{}]+)\}", item)
        journal = braced_command(item, "textit")
        year_match = re.search(r"\((19|20)\d{2}\)", item)
        impact_match = re.search(r"\[Q[\d.-]*-IF\s*([\d.]+)\]", item, re.IGNORECASE)

        publications.append({
            "citation": latex_to_html(item),
            "url": href.group(1).strip() if href else None,
            "journal": latex_to_html(journal).strip() if journal else None,
            "year": int(year_match.group(0).strip("()")) if year_match else None,
            "impact_factor": float(impact_match.group(1)) if impact_match else None,
        })

    return publications


def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("files/CV/CV_Prakhar_v1.tex")
    output = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("_data/publications.json")

    publications = parse_publications(source)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(publications, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Parsed {len(publications)} peer-reviewed publications into {output}")


if __name__ == "__main__":
    main()
