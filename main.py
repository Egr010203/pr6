import numpy as np



edge_list = [(0, 1), (1, 2), (2, 3), (3, 1), (4, 0), (4, 1), (4, 2), (4, 3)]


ordered_edge_list = sorted(edge_list)


adj_matrix = np.zeros((5, 5), dtype=int)
for u, v in edge_list:
    adj_matrix[u][v] = 1


inc_matrix = np.zeros((5, len(edge_list)), dtype=int)
for i, (u, v) in enumerate(edge_list):
    inc_matrix[u][i] = -1
    inc_matrix[v][i] = 1


adj_list = {i: [] for i in range(5)}
for u, v in edge_list:
    adj_list[u].append(v)



def get_outgoing_edges(graph, rep_name, node_index):
    result = []
    
    if rep_name == "матрица смежности":
        for col in range(len(graph)):
            if graph[node_index][col] == 1:
                result.append((node_index, col))
                
    elif rep_name == "матрица инцидентности":
        for col in range(graph.shape[1]):
            if graph[node_index][col] == -1:
                target = np.where(graph[:, col] == 1)[0][0]
                result.append((node_index, target))
                
    elif rep_name == "список смежности":
        if node_index in graph:
            for neighbor in graph[node_index]:
                result.append((node_index, neighbor))
                
    elif rep_name in ["список дуг", "упорядоченный список дуг"]:
        for u, v in graph:
            if u == node_index:
                result.append((u, v))
                
    return result




def convert_graph(graph, from_type, to_type):

    temp_edges = []
    num_nodes = 0

    if from_type == "матрица смежности":
        num_nodes = len(graph)
        for i in range(num_nodes):
            for j in range(num_nodes):
                if graph[i][j] == 1:
                    temp_edges.append((i, j))
    elif from_type == "матрица инцидентности":
        num_nodes = graph.shape[0]
        for col in range(graph.shape[1]):
            u = np.where(graph[:, col] == -1)[0][0]
            v = np.where(graph[:, col] == 1)[0][0]
            temp_edges.append((u, v))
    elif from_type == "список смежности":
        num_nodes = len(graph)
        for u, neighbors in graph.items():
            for v in neighbors:
                temp_edges.append((u, v))
    elif from_type == "список дуг":
        temp_edges = graph
        num_nodes = max(max(u, v) for u, v in temp_edges) + 1


    if to_type == "матрица смежности":
        res = np.zeros((num_nodes, num_nodes), dtype=int)
        for u, v in temp_edges: res[u][v] = 1
        return res
    elif to_type == "матрица инцидентности":
        res = np.zeros((num_nodes, len(temp_edges)), dtype=int)
        for i, (u, v) in enumerate(temp_edges):
            res[u][i] = -1
            res[v][i] = 1
        return res
    elif to_type == "список смежности":
        res = {i: [] for i in range(num_nodes)}
        for u, v in temp_edges: res[u].append(v)
        return res
    elif to_type == "список дуг":
        return temp_edges
    
    return None


print("Задание 3: Дуги из вершины 4 (через матрицу смежности):")
print(get_outgoing_edges(adj_matrix, "матрица смежности", 4))

print("\nЗадание 4: Перевод из списка смежности в матрицу смежности:")
new_matrix = convert_graph(adj_list, "список смежности", "матрица смежности")
print(new_matrix)