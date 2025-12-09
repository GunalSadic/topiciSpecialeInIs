import os
import sys
import glob
import janux as jx

def sanitize_file(file_path):
    print(f"Sanitizing {file_path}...")
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
    except Exception as e:
        print(f"[ERROR] Could not read file: {e}")
        return

    new_lines = []
    found_roundabout = False
    
    for line in lines:
        # Filter out roundabout tags
        if "<roundabout" in line:
            found_roundabout = True
            continue
        
        # Ensure we don't have multiple closing tags
        if "</edges>" in line:
            continue
            
        new_lines.append(line)

    # Re-add the closing tag explicitly at the end if the file isn't empty
    if new_lines and new_lines[-1].strip() != "</edges>":
        new_lines.append("</edges>\n")

    try:
        with open(file_path, 'w') as f:
            f.writelines(new_lines)
    except Exception as e:
        print(f"[ERROR] Could not write to file: {e}")
        return
    
    if found_roundabout:
        print(f"   [FIXED] Removed <roundabout> tags from file.")
    else:
        print(f"   [INFO] No <roundabout> tags found (checking structure).")

# --- 1. FIND FILES ---
print("--- STARTING NETWORK SANITIZER ---")
current_dir = os.getcwd()
print(f"Searching in: {current_dir}")

search_pattern = os.path.join(current_dir, "**", "bucharest.edg.xml")
found_files = glob.glob(search_pattern, recursive=True)

# --- IMPROVED ERROR MESSAGE ---
if not found_files:
    print("\n" + "!"*50)
    print("[CRITICAL ERROR] Could not find 'bucharest.edg.xml'")
    print("!"*50)
    print(f"1. Checked directory tree starting at: {current_dir}")
    print("2. Make sure you are running this script from the '/routeRL/RouteRL/' folder.")
    print("3. Check if the file actually exists in 'routerl/networks/bucharest/'.")
    print("4. If the file is missing, run 'netconvert' to generate it.")
    sys.exit(1)

edge_file = found_files[0]
NET_DIR = os.path.dirname(edge_file)
NETWORK_NAME = "bucharest"
conn_file = os.path.join(NET_DIR, f"{NETWORK_NAME}.con.xml")
node_file = os.path.join(NET_DIR, f"{NETWORK_NAME}.nod.xml")

print(f"[SUCCESS] Found file at: {edge_file}")

# --- 2. RUN SANITIZER ---
sanitize_file(edge_file)

# --- 3. VERIFY GRAPH ---
print("\nAttempting to build Janux Graph...")
try:
    # Force rebuild
    network = jx.build_digraph(conn_file, edge_file, node_file)
    node_count = len(network.nodes)
    
    if node_count == 0:
        print("\n[FAILURE] Graph is STILL empty.")
        print("There is likely a syntax error in your XML.")
    else:
        print(f"\n[SUCCESS] Graph built with {node_count} nodes!")
        
        # GET VALID IDS
        valid_ids = list(network.nodes)
        # Ensure we have enough IDs to sample
        if len(valid_ids) >= 2:
            sample = valid_ids[:2]
            print("\n" + "="*50)
            print("   UPDATE YOUR ods.json WITH THESE IDS:")
            print("="*50)
            print(f'   "origins": ["{sample[0]}"],')
            print(f'   "destinations": ["{sample[1]}"]')
            print("="*50 + "\n")
        else:
            print("[WARNING] Graph built but contains fewer than 2 nodes.")

except Exception as e:
    print(f"\n[ERROR] Crashed while building graph: {e}")