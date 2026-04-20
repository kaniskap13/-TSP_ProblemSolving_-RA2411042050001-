import streamlit as st
import itertools
import time
import math
import networkx as nx
import matplotlib.pyplot as plt

st.set_page_config(page_title="TSP Travel Planner", layout="wide")

st.title("🌴 Tourist Travel Planner (TSP Solver)")
st.write("Find the shortest route visiting all cities and returning to the start.")

# -----------------------------
# INPUT SECTION
# -----------------------------
cities_input = st.text_input(
    "Enter cities (comma separated)",
    "Chennai, Madurai, Coimbatore, Salem"
)

cities = [c.strip() for c in cities_input.split(",") if c.strip()]
n = len(cities)

if n < 2:
    st.warning("Enter at least 2 cities")
    st.stop()

st.subheader("📏 Distance Matrix (km)")

matrix = []
for i in range(n):
    row_input = st.text_input(
        f"Distances from {cities[i]}",
        ",".join(["0"] * n),
        key=f"row_{i}"
    )
    try:
        row = [float(x) for x in row_input.split(",")]
        if len(row) != n:
            st.error(f"Row {i+1} must have {n} values")
            st.stop()
    except:
        st.error("Invalid matrix values")
        st.stop()
    matrix.append(row)

# -----------------------------
# TSP SOLVER (BRUTE FORCE)
# -----------------------------
def solve_tsp(matrix):
    n = len(matrix)
    min_cost = float("inf")
    best_route = []

    for perm in itertools.permutations(range(1, n)):
        cost = matrix[0][perm[0]]

        for i in range(len(perm) - 1):
            cost += matrix[perm[i]][perm[i+1]]

        cost += matrix[perm[-1]][0]

        if cost < min_cost:
            min_cost = cost
            best_route = [0] + list(perm) + [0]

    return best_route, min_cost

# -----------------------------
# SOLVE BUTTON
# -----------------------------
if st.button("🚀 Solve Route"):
    start = time.time()
    route, distance = solve_tsp(matrix)
    end = time.time()

    route_names = [cities[i] for i in route]

    st.success("Optimal route found!")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🗺️ Route")
        st.write(" → ".join(route_names))

        st.subheader("📊 Stats")
        st.write(f"**Distance:** {distance} km")
        st.write(f"**Time:** {(end - start)*1000:.2f} ms")

    # -----------------------------
    # GRAPH VISUALIZATION
    # -----------------------------
    with col2:
        st.subheader("📍 Visualization")

        G = nx.Graph()

        for i, city in enumerate(cities):
            G.add_node(i, label=city)

        for i in range(n):
            for j in range(i+1, n):
                G.add_edge(i, j, weight=matrix[i][j])

        pos = nx.spring_layout(G, seed=42)

        fig, ax = plt.subplots()

        nx.draw(G, pos, with_labels=True, labels={i: cities[i] for i in range(n)},
                node_color="skyblue", node_size=800, ax=ax)

        route_edges = [(route[i], route[i+1]) for i in range(len(route)-1)]

        nx.draw_networkx_edges(G, pos, edgelist=route_edges,
                               edge_color="red", width=2.5, ax=ax)

        st.pyplot(fig)