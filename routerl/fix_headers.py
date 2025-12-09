import os
import sys
import re

def strip_namespace(file_path, tag_name):
    print(f"Processing {file_path}...")
    
    if not os.path.exists(file_path):
        print(f"   [SKIP] File not found: {file_path}")
        return

    with open(file_path, 'r') as f:
        content = f.read()

    # Regex to find the opening tag with all its messy attributes
    # e.g. <edges version="1.16" xmlns:xsi="...">
    # and replace it with just <edges>
    pattern = f"<{tag_name}[^>]*>"
    new_content = re.sub(pattern, f"<{tag_name}>", content, count=1)

    if content == new_content:
        print(f"   [INFO] No complex header found (or already fixed).")
    else:
        with open(file_path, 'w') as f:
            f.write(new_content)
        print(f"   [SUCCESS] Stripped namespace headers.")

# --- LOCATE FILES ---
base_dir = os.path.join("routerl", "networks", "bucharest")
if not os.path.exists(base_dir):
    # Fallback search
    import glob
    found = glob.glob("**/bucharest.nod.xml", recursive=True)
    if not found:
        print("Could not find network files.")
        sys.exit(1)
    base_dir = os.path.dirname(found[0])

print(f"Targeting directory: {base_dir}")

strip_namespace(os.path.join(base_dir, "bucharest.nod.xml"), "nodes")
strip_namespace(os.path.join(base_dir, "bucharest.edg.xml"), "edges")
strip_namespace(os.path.join(base_dir, "bucharest.con.xml"), "connections")

print("\n--- Headers Fixed. Try running main.py now. ---")