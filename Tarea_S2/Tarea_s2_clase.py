class Ave:
    def __init__(self, nombre, especie, puede_volar):
        self.nombre = nombre
        self.especie = especie
        self.puede_volar = puede_volar
    
    def describir(self):
        if self.puede_volar:
            return f"{self.nombre} ({self.especie}) Si puede volar"
        else:
            return f"{self.nombre} ({self.especie}) No puede volar"
    
    def cantar(self):
        print(f"{self.nombre} dice: ¡Pío pío!")

if __name__ == "__main__":
    gallo = Ave("Gallo", "Gallo carioco", False)
    aguila = Ave("Águila", "Aguila real", True)
    pingino = Ave("Pinguino", "Pingüino raks", False)
    colibri = Ave("Colibrí", "Colibrí dorado", True)
    
    print(gallo.describir())
    print(aguila.describir())
    print(pingino.describir())
    print(colibri.describir())
    
    gallo.cantar()
    aguila.cantar()
    colibri.cantar()