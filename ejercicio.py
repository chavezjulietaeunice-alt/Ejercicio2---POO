# Clase base
class Mago:
    def hechizos(self):
        print("El DarkLord lanza un hechizo oscuro")


# Clase Guerrero hereda de Mago
class Guerrero(Mago):
    def defensa(self):
        print("El DarkLord usa una defensa poderosa")


# Clase Elfo hereda de Mago
class Elfo(Mago):
    def aura(self):
        print("El DarkLord activa un aura mágica")


# DarkLord hereda de Guerrero y Elfo
class DarkLord(Guerrero, Elfo):
    pass


# Crear objeto
dark = DarkLord()

# Usar métodos heredados
dark.hechizos()
dark.defensa()
dark.aura()

# Mostrar el MRO
print("\nMRO con herencia (Guerrero, Elfo):")
print(DarkLord.__mro__)


# Cambiando el orden de herencia

class DarkLord2(Elfo, Guerrero):
    pass


# Crear objeto
dark2 = DarkLord2()

# Usar métodos heredados
dark2.hechizos()
dark2.defensa()
dark2.aura()

# Mostrar el nuevo MRO
print("\nMRO con herencia (Elfo, Guerrero):")
print(DarkLord2.__mro__)