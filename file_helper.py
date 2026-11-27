from film import Film


def stampa_film(lista_film: list[Film]):
    # Scorre tutti gli indici della lista
    for i in range(len(lista_film)):
        print(lista_film[i])

def calcola_media(lista_film: list[Film]):
    """Calcola e restituisce la media dei voti dei film nella lista."""
    # Controllo di sicurezza: se la lista è vuota, restituisce 0 per evitare divisioni per zero
    if len(lista_film) == 0:
        return 0
    
    somma = 0  
    # Cicla su ogni film per sommare il rispettivo voto
    for i in range(len(lista_film)):
        somma = somma + lista_film[i].voto
    
    # Calcola la media dividendo la somma totale per il numero di film
    return somma / len(lista_film)

def film_migliore(lista_film: list[Film]):
    # Controllo di sicurezza: se la lista è vuota, non c'è nessun film da restituire
    if len(lista_film) == 0:
        return None
    # Variabili di appoggio per tenere traccia del voto massimo e del relativo film
    max = 0
    film = None
    
    # Scorre tutta la lista per confrontare i voti
    for i in range(len(lista_film)):
        # Se il voto del film attuale è maggiore del massimo trovato finora...
        if lista_film[i].voto > max:
            #aggiorna il voto massimo e salva il film corrente come il migliore
            max = lista_film[i].voto
            film = lista_film[i]
            
    # Restituisce il film che ha ottenuto il voto più alto
    return film
