# Definisce la classe Film che rappresenta un singolo oggetto film
class Film:

    # Metodo costruttore: inizializza un nuovo oggetto Film con id, titolo, genere e voto
    def __init__(self,id: int ,titolo: str ,genere: str ,voto: float):
        self.id = id          
        self.titolo = titolo     
        self.genere = genere 
        self.voto = voto      

    # Metodo speciale che definisce come rappresentare l'oggetto come stringa (es. quando usi print)
    def __str__ (self):
        return f"id:{self.id}, titolo:{self.titolo}, genere:{self.genere}, voto:{self.voto}"
