from database import aggiungi_film, elimina_film, leggi_film
from file_helper import stampa_film, film_migliore, calcola_media

while True:
    scelta = int( input('''
    1. Aggiungi un film
    2. Mostra tutti i film
    3. Elimina un film
    4. Statistiche (media e film migliore)
    0. Esci
    '''))
    if scelta == 1:
        titolo = input("inserisci il titolo del film")
        genere = input("inserisci il genere del film")
        voto =float( input("inserisci il voto del film"))
        aggiungi_film(titolo, genere,voto)
    if scelta == 2:
        lista_film = leggi_film()
        stampa_film(lista_film) 
    
    if scelta == 3:
        id =int( input("inserisci id"))
        elimina_film(id)
    if scelta == 4:
        lista_film = leggi_film()
        migliore = film_migliore(lista_film)
        media = calcola_media(lista_film)
        print(f"film miglire:{migliore},media {media}")
    if scelta == 0:
        break
            
    



      
    
    
        