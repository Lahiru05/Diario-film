import sqlite3

from film import Film


# Funzione che crea la tabella 'film' nel database se non esiste già
def crea_tabella():
    # Apre la connessione al file 'film.db' (lo crea se non esiste)
    conn = sqlite3.connect("film.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS film (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titolo TEXT,
            genere TEXT,
            voto INTEGER
        )
    """)
    # Salva (conferma) le modifiche apportate al database
    conn.commit()
    # Chiude la connessione al database
    conn.close()


# Funzione che legge tutti i film salvati nel database
def leggi_film():
    # Si connette al file 'film.db'
    conn = sqlite3.connect("film.db")
    # Esegue la query SELECT e recupera tutte le righe trovate come lista di tuple
    righe = conn.execute("SELECT id, titolo, genere, voto FROM film").fetchall()
    # Chiude la connessione al database
    conn.close()
    # Crea una lista vuota per contenere gli oggetti Film
    lista = []

    # Cicla su ogni riga restituita dalla query
    for r in righe:
        # Crea un oggetto Film passando i 4 campi della riga e lo aggiunge alla lista
        lista.append(Film(r[0], r[1], r[2], r[3]))
    # Restituisce la lista completa di oggetti Film
    return lista


def aggiungi_film(titolo, genere, voto):
    conn = sqlite3.connect("film.db")

    conn.execute("Insert into film (titolo, genere, voto) values (?,?,?)", (titolo, genere, voto))
    conn.commit()
    conn.close()
    

def elimina_film(id):
    conn = sqlite3.connect("film.db")
    conn.execute("Delete from film where id = ?", (id,))
    conn.commit()
    conn.close()

def cerca_genere(genere):
    # Si connette al file 'film.db'
    conn = sqlite3.connect("film.db")
    # Esegue la query SELECT e recupera tutte le righe trovate come lista di tuple
    righe = conn.execute("SELECT  id, titolo, genere, voto FROM film WHERE genere = ? ", (genere,)).fetchall()
    # Chiude la connessione al database
    conn.close()
    # Crea una lista vuota per contenere gli oggetti Film
    lista = []

    # Cicla su ogni riga restituita dalla query
    for r in righe:
        # Crea un oggetto Film passando i 4 campi della riga e lo aggiunge alla lista
        lista.append(Film(r[0], r[1], r[2], r[3]))
    # Restituisce la lista completa di oggetti Film
    return lista
