import os
import sys
import janux as jx

# --- CONFIGURATION ---
ROUTERL_DIR = os.path.abspath("routerl")
NETWORK_NAME = "bucharest"
NET_DIR = os.path.join(ROUTERL_DIR, "networks", NETWORK_NAME)

# Define paths exactly as your Simulator does now
node_file = os.path.join(NET_DIR, f"{NETWORK_NAME}.nod.xml")
edge_file = os.path.join(NET_DIR, f"{NETWORK_NAME}.edg.xml")
conn_file = os.path.join(NET_DIR, f"{NETWORK_NAME}.con.xml")

print(f"--- DIAGNOSTIC START ---")
print(f"Checking directory: {NET_DIR}")

# 1. CHECK IF FILES EXIST AND HAVE CONTENT
files = {"Node": node_file, "Edge": edge_file, "Conn": conn_file}
all_exist = True
for name, path in files.items():
    if os.path.exists(path):
        size = os.path.getsize(path)
        print(f"[OK] {name} file found: {path} ({size} bytes)")
        if size < 100:
            print(f"     WARNING: File seems very small/empty!")
    else:
        print(f"[FAIL] {name} file MISSING: {path}")
        all_exist = False

if not all_exist:
    print("\nCRITICAL: One or more network files are missing.")
    print("Please run 'netconvert' inside the network folder again.")
    sys.exit()

# 2. ATTEMPT TO BUILD GRAPH
print("\nAttempting to build Janux Graph...")
try:
    network = jx.build_digraph(conn_file, edge_file, node_file)
    node_count = len(network.nodes)
    print(f"Graph built successfully.")
    print(f"Total Nodes: {node_count}")
    print(f"Total Edges: {len(network.edges)}")
    
    if node_count == 0:
        print("FAILURE: Graph was built but contains 0 nodes. Check your .edg.xml file!")
    else:
        print("\n--- SAMPLE VALID IDS ---")
        # Print 5 valid IDs to copy-paste
        import random
        valid_ids = list(network.nodes)
        print(f"Valid Origins/Destinations you can use in ods.json:")
        print(valid_ids[:5])
        
        # Check specific ID if you want
        my_id = "11189079178"
        print(f"\nChecking for ID '{my_id}': {'FOUND' if my_id in network.nodes else 'NOT FOUND'}")

except Exception as e:
    print(f"\nCRITICAL ERROR while building graph:\n{e}")

print("--- DIAGNOSTIC END ---")