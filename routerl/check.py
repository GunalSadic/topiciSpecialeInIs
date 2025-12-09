import os
import sys
import glob
import xml.etree.ElementTree as ET

print("--- XML INTEGRITY CHECK ---")

# 1. Find the files automatically
current_dir = os.getcwd()
edge_files = glob.glob(os.path.join(current_dir, "**", "bucharest.edg.xml"), recursive=True)

if not edge_files:
    print("[ERROR] Could not find 'bucharest.edg.xml'. Check your folder structure.")
    sys.exit(1)

edge_path = edge_files[0]
net_dir = os.path.dirname(edge_path)
node_path = os.path.join(net_dir, "bucharest.nod.xml")

print(f"Checking Edge File: {edge_path}")

# 2. Check Edge File
try:
    tree = ET.parse(edge_path)
    root = tree.getroot()
    edges = root.findall('edge')
    print(f"   [PASS] Valid XML structure.")
    print(f"   [INFO] Found {len(edges)} <edge> tags.")
except ET.ParseError as e:
    print(f"   [FAIL] XML Parse Error: {e}")
    print("   The file is corrupt (syntax error).")
    sys.exit(1)

# 3. Check Node File
print(f"\nChecking Node File: {node_path}")
if not os.path.exists(node_path):
    print("   [FAIL] File does not exist.")
    sys.exit(1)

try:
    tree = ET.parse(node_path)
    root = tree.getroot()
    nodes = root.findall('node')
    print(f"   [PASS] Valid XML structure.")
    print(f"   [INFO] Found {len(nodes)} <node> tags.")
    
    # 4. Print 3 valid IDs from the actual parsed file
    print("\n--- VALID IDs FROM FILE ---")
    valid_ids = [n.get('id') for n in nodes[:3]]
    print(f"You can safely use these in ods.json: {valid_ids}")

except ET.ParseError as e:
    print(f"   [FAIL] XML Parse Error: {e}")