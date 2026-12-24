import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))

CATEGORIES = [
    ("Java", "Java"),
    ("JavaScript", "JavaScript"),
    ("Spring", "Spring"),
    ("JPA", "JPA"),
    ("DB", "DB"),
    ("알고리즘 및 자료구조", "알고리즘-및-자료구조"),
    ("기본 CS", "기본-CS"),
]


def get_main_question(content):
    match = re.search(r"^## Q\. (.+)$", content, re.MULTILINE)
    return match.group(1) if match else None


def count_questions(dir_path):
    count = 0
    if not os.path.isdir(dir_path):
        return count
    for fname in os.listdir(dir_path):
        if fname.lower().endswith(".md"):
            fpath = os.path.join(dir_path, fname)
            with open(fpath, encoding="utf-8") as f:
                content = f.read()
            if get_main_question(content):
                count += 1
    return count


def get_links(dir_path, dir_name):
    links = []
    if not os.path.isdir(dir_path):
        return links
    for fname in sorted(os.listdir(dir_path)):
        if not fname.lower().endswith(".md"):
            continue
        fpath = os.path.join(dir_path, fname)
        with open(fpath, encoding="utf-8") as f:
            content = f.read()
        title = get_main_question(content)
        if title:
            links.append(f"- [{title}]({dir_name}/{fname})")
    return links


readme_path = os.path.join(ROOT, "README.md")
with open(readme_path, encoding="utf-8") as f:
    readme = f.read()

# Categories 섹션만 교체
categories_block = "## Categories\n"
for label, dirname in CATEGORIES:
    dir_path = os.path.join(ROOT, dirname)
    count = count_questions(dir_path)
    links = get_links(dir_path, dirname)
    categories_block += f"\n### {label} ({count})\n"
    if links:
        categories_block += "\n" + "\n".join(links) + "\n"

new_readme = re.sub(
    r"## Categories\n.*?(?=\n## |\Z)",
    categories_block,
    readme,
    flags=re.DOTALL,
)

with open(readme_path, "w", encoding="utf-8") as f:
    f.write(new_readme)

print("README.md 업데이트 완료")
for label, dirname in CATEGORIES:
    dir_path = os.path.join(ROOT, dirname)
    print(f"  {label}: {count_questions(dir_path)}개")
