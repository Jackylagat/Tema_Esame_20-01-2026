import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self._artists_dictionary = {}
        self._nodes = []
        self.selected_artist = None

        self._best_path = []
        self_best_weight = -1

        self.load_all_artists()

    def load_all_artists(self):
        self._artists_list = DAO.get_all_artists()
        for a in self._artists_list:
            self._artists_dictionary[a.id] = a

    def load_artists_with_min_albums(self, min_albums):
        self._nodi = DAO.get_artists_with_min_albums(min_albums)



    def build_graph(self):
        self._graph.clear()
        self._graph.add_nodes_from(self._nodi)

        connections = DAO.get_edges(self._artists_dictionary)
        for c in connections:
            # controllo che gli artisti facciano parte dei nodi, e li filtro
            if c.artist1 in self._graph and c.artist2 in self._graph:
                self._graph.add_edge(c.artist1, c.artist2, weight=c.n_genres)

        return self._graph


    def get_sorted_neighbors(self, v0):
        neighbors_tuples = []
        for v in self._graph.neighbors(v0):
            neighbors_tuples.append((v, self._graph[v0][v]['weight']))
        neighbors_tuples.sort(key=lambda x: x[0].id)
        return neighbors_tuples

    def find_max_path(self, v0, n_art, min_duration_in_ms):
        valid_artists = DAO.get_artists_with_long_track(min_duration_in_ms, self._artists_dictionary)

        self._best_path = []
        self._best_weight = -1




    def ricorsione(self, parziale, n_art, valid_artists):
        # Condizione finale: la lunghezza di parziale è uguale al numero massimo di artisti






    def _path_weight(self, path):
        total = 0
        for i in range(len(path) - 1):
            total += self._graph[path[i]][path[i+1]]['weight']
        return total






