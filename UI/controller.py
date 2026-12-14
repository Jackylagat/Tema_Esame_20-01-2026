import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        try:
            soglia = int(self._view.txtNumAlbumMin)
        except ValueError:
            self._view.show_alert('Devi inserire un numero intero!')

        if soglia < 0:
            self._view.show_alert('Devi inserire un numero positivo!')

        self._model.load_artists_with_min_albums(soglia)
        graph = self._model.build_graph()

        self._view.txt_result.controls.clear()
        self._view.txt_result.append(
            ft.Text(f'Grafo creato: {graph.number_of_nodes()} nodi (artisti), {graph.number_of_edges()} archi'))

        self._view.ddArtist.options.clear()
        self._view.ddArtist.value = None
        for a in graph.nodes:
            self._view.ddArtist.options.append(ft.dropdown.Option(text=a.nome, key=a.id))

        # Abilito i controlli e i pulsanti
        self._view.ddArtist.disabled = False
        self._view.btnArtistsConnected.disabled = False
        self._view.txtMaxArtists.disabled = False
        self._view.txtMinDuration.disabled = False
        self._view.btnSearchArtists.disabled = False

        self._view.update_page()

    def read_dropdown(self):
        id_artist = int(self._view.ddArtist.value)
        self._model.selected_artist = self._model._artists_dictionary[id_artist]

    def handle_connected_artists(self, e):
        u = self._model.selected_artist
        if u is None:
            self._view.show_alert('Selezionare un artista')
            return

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f'Artisti collegati a {u.name}:'))
        i = 1
        for (v, weight) in self._model.get_sorted_neighbors(u):
            self._view.txt_result.controls.append(ft.Text(f'{i}) {v.name} - generi in comune: {weight}'))
            i += 1
        self._view.update_page()

    def handle_cerca_cammino(self, e):
        try:
            min_duration_in_ms = float(self._view.txtMinDuration)
            n_art = int(self.txtMaxArtists)
        except ValueError:
            self._view.show_alert('Valori non validi per la durata minima e il numero massimo di artisti')

        if min_duration_in_ms <= 0 or








