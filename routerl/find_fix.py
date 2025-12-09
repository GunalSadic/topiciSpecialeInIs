import os
import sys
import glob
import janux as jx

# --- AUTOMATIC FILE FINDER ---
# This will search for 'bucharest.nod.xml' starting from the current folder
print("Searching for network files...")
search_pattern = os.path.join(os.getcwd(), "**", "bucharest.nod.xml")
found_files = glob.glob(search_pattern, recursive=True)

if not found_files:
    print("\n[CRITICAL ERROR] Could not find 'bucharest.nod.xml' anywhere!")
    print(f"Searched in: {os.getcwd()}")
    sys.exit()

# We found the file, so we know the correct directory
node_file = found_files[0]
NET_DIR = os.path.dirname(node_file)
NETWORK_NAME = "bucharest"

print(f"\n[SUCCESS] Found network directory: {NET_DIR}")

edge_file = os.path.join(NET_DIR, f"{NETWORK_NAME}.edg.xml")
conn_file = os.path.join(NET_DIR, f"{NETWORK_NAME}.con.xml")

# --- CHECK GRAPH INTEGRITY ---
print("Building Graph to find valid IDs...")
try:
    network = jx.build_digraph(conn_file, edge_file, node_file)
    node_count = len(network.nodes)
    
    if node_count == 0:
        print("\n[FAILURE] The files exist, but the graph is empty (0 nodes).")
        print("This means your .edg.xml file might be empty or corrupt.")
        print("SOLUTION: Run 'netconvert' again.")
    else:
        print(f"[SUCCESS] Graph built with {node_count} nodes.")
        
        # GET VALID IDS
        import random
        valid_ids = list(network.nodes)
        sample = valid_ids[:5]
        
        print("\n" + "="*50)
        print("   COPY THESE EXACT IDS INTO YOUR ods.json FILE")
        print("="*50)
        print(f'   "origins": ["{sample[0]}"],')
        print(f'   "destinations": ["{sample[1]}"]')
        print("="*50 + "\n")

except Exception as e:
    print(f"\n[ERROR] Crashed while building graph: {e}")