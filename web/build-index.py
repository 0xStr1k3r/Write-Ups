import os, json

def list_markdown_files(base_dir="."):
    md_files = []
    for root, _, files in os.walk(base_dir):
        for file in files:
            if file.endswith(".md"):
                path = os.path.join(root, file)
                md_files.append(os.path.relpath(path, base_dir))
    return md_files

if __name__ == "__main__":
    files = list_markdown_files("..")
    with open("files.json", "w") as f:
        json.dump(files, f, indent=4)
    print(f"[+] Updated files.json with {len(files)} markdown files.")
