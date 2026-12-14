from database.DB_connect import DBConnect
from model.artist import Artist
from model.connection import Connection

class DAO:

    @staticmethod
    def get_all_artists():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                    SELECT *
                    FROM artist a
                    """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_artists_with_min_albums(soglia):

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT a.id as id, a.name as nome, count(al.id) as num_album
                FROM artist a, album al 
                WHERE al.artist_id = a.id
                GROUP BY a.id, a.name
                HAVING COUNT(al.id) >= %s"""
        cursor.execute(query, (soglia, ))
        for row in cursor:
            artist = Artist(id=row['id'], name=row['nome'], num_album=row['num_album'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result



    @staticmethod
    def get_edges(artist_dictionary):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """SELECT al1.artist_id as artist_id1, al2.artist_id as artist_id2, COUNT(DISTINCT t1.genre_id) as n_genres
                   FROM album al1, album al2, track t1, track t2
                   WHERE t1.album_id1 = al1.id 
                   and t2.album_id = al2.id
                   and t1.album_id = t2.genre_id
                   and al1._artist_id < al2.artist_id
                   GROUP BY al1.artist_id, al2.artist_id"""
        cursor.execute(query)
        for row in cursor:
            artist1 = row[artist_dictionary['artist_id1']]
            artist2 = row[artist_dictionary['artist_id2']]
            result.append(Connection(artist1, artist2, row['n_genres']))
        cursor.close()
        conn.close()
        return result



    def get_artists_with_long_track(min_duration_in_ms, artists_dictionary):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """SELECT DISTINCT al.artist_id
                   FROM album al, track tr
                   WHERE tr.album_id = al_id
                   AND tr.milliseconds>= %s"""
        cursor.execute(query, (min_duration_in_ms, ))
        for row in cursor:
            artist = artists_dictionary[row['artist_id1']]
            result.append(artist)
        cursor.close()
        conn.close()
        return result