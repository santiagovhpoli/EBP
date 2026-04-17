from ayudas import *
from imagenes import *
from progreso import *


#zona de variables

class fondoPrincipal:
    size = VECTOR(ANCHO, ALTO)
    coord = VECTOR(0,0)
    archivo = pygame.image.load(fondoNaturaleza).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

class logoPrincipal:
    size = VECTOR(300,300)
    coord = VECTOR(MEDIO_ANCHO-150,MEDIO_ALTO-400)
    archivo = pygame.image.load(logoPrincipal).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

class imagenRana:
    size = VECTOR(300,300)
    coord = VECTOR(MEDIO_ANCHO+350,ALTO-240)
    archivo = pygame.image.load(rana).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

class imagenMonoD:
    size = VECTOR(800,800)
    coord = VECTOR(MEDIO_ANCHO-920,ALTO-580)
    archivo = pygame.image.load(monoDerecha).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

class tituloPrincipal:
    texto = 'Cruce Salvaje'
    size = 60
    color = negro
    font = fuenteKomika
    coord = VECTOR(MEDIO_ANCHO-230,300)

'''
class textoBarra:
    texto = 'Cargando...'
    size = 30
    color = negro
    font = letra1
    coord = VECTOR(MEDIO_ANCHO-90,ALTO-50)
'''

class textoBarra:
    texto = 'Cargando......................'
    size = 30
    color = negro
    font = letra1
    coord = VECTOR(MEDIO_ANCHO-130,ALTO-50)
    contador = 0
    velocidad = 3

class barraProgreso:
    size = VECTOR(600,40)
    coord = VECTOR(MEDIO_ANCHO-300,ALTO-60)
    color = colorJungle
    progress = 0
    progress_increment = 1
    completed = False

musicaJungle2.play(-1)

#zona de funciones

def ventana1():
    desplazarFondo(fondoPrincipal)
    imagen(logoPrincipal)
    progreso(barraProgreso)
    mostrarTextoTTF(tituloPrincipal)
    #mostrarTextoSistema(textoBarra)
    mostrarTextoSistemaMaquinaDeEscribir(textoBarra)
    imagen(imagenRana)
    imagen(imagenMonoD)

    if barraProgreso.completed:
        
        musicaJungle2.stop()
        musicaJungle.play(-1)
        Ayudas.actual = 'ventana2'
        barraProgreso.completed = False
        barraProgreso.progress = 0
        reiniciarTemporizador()

#zona de ejecucion