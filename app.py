import streamlit as st
from collections import deque

st.set_page_config(page_title="Uninformed Search Algorithms", layout="wide")

st.title("🔍 Lab Program 1: Uninformed Search Algorithms")
st.subheader("Breadth First Search (BFS) and Depth First Search (DFS)")

# -----------------------------
# Graph Input Section
# -----------------------------
st.sidebar.header("Graph Input")

num_nodes = st.sidebar.number_input("Number of Nodes", min_value=1, max_value=20, value=5)

st.sidebar.write("Enter edges (format: A B means A -> B)")
edges_input = st.sidebar.text_area("Edges (one per line)", 
"""0 1
0 2
1 3
2 4""")

start_node = st.sidebar.text_input("Start Node", "0")


def create_graph(edges_text):
    graph = {}
    lines = edges_text.strip().split("\n")
    
    for line in lines:
        if line.strip():
            u, v = line.split()
            
            if u not in graph:
                graph[u] = []
            if v not in graph:
                graph[v] = []
                
            graph[u].append(v)
    
    return graph

graph = create_graph(edges_input)

st.subheader("📌 Adjacency List Representation")
st.json(graph)

# -----------------------------
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    traversal = []
    
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            traversal.append(node)
            queue.extend(graph[node])
    
    return traversal

# -----------------------------
# DFS Implementation
# -----------------------------
def dfs(graph, start, visited=None, traversal=None):
    if visited is None:
        visited = set()
        traversal = []
    
    visited.add(start)
    traversal.append(start)
    
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited, traversal)
    
    return traversal

# -----------------------------
# Execute Algorithms
# -----------------------------
if st.button("Run BFS & DFS"):
    if start_node not in graph:
        st.error("Start node not found in graph!")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🔵 BFS Traversal")
            bfs_result = bfs(graph, start_node)
            st.success(" → ".join(bfs_result))
        
        with col2:
            st.subheader("🟢 DFS Traversal")
            dfs_result = dfs(graph, start_node)
            st.success(" → ".join(dfs_result))

# -----------------------------
# Complexity Comparison
# -----------------------------
st.subheader("⏱ Time & Space Complexity Comparison")

st.markdown("""
### 🔵 Breadth First Search (BFS)
- **Time Complexity:** O(V + E)
- **Space Complexity:** O(V)
- Uses Queue (FIFO)
- Explores level by level

### 🟢 Depth First Search (DFS)
- **Time Complexity:** O(V + E)
- **Space Complexity:** O(V)
- Uses Recursion / Stack
- Explores depth first

---

### 📊 Comparison Summary

| Algorithm | Time Complexity | Space Complexity | Data Structure Used |
|-----------|----------------|------------------|---------------------|
| BFS       | O(V + E)      | O(V)             | Queue               |
| DFS       | O(V + E)      | O(V)             | Stack / Recursion   |

Where:
- V = Number of vertices
- E = Number of edges
""")

st.info("Both BFS and DFS have the same time complexity, but BFS generally consumes more memory for wide graphs.")
