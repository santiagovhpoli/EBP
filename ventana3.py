from ayudas import *
from imagenes import *
from boton import *

#zona de variables

class fondoVentana3:
    size = VECTOR(ANCHO, ALTO)
    coord = VECTOR(0,0)
    archivo = pygame.image.load(fondoOscuro).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

class logoVentana3:
    size = VECTOR(200,200)
    coord = VECTOR(MEDIO_ANCHO-100,MEDIO_ALTO-400)
    archivo = pygame.image.load(logoPrincipal).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

class tituloVentana3:
    texto = 'Cruce Salvaje'
    size = 100
    color = blanco
    font = fuentePixel
    coord = VECTOR(MEDIO_ANCHO-220,180)

class botonSiguienteVent:
    boton = None
    click = False
    texto = 'Siguiente Ventana'
    font = simsun
    fontSize = 20
    colorInactivo = gris
    colorActivo = negro
    colorTexto = blanco
    coord = VECTOR(ANCHO-250,ALTO-100)
    size = VECTOR(200,50)
    borde = False
    tipo = 'system' # 'ttf'

class textoTemporal3:
    texto = 'BIENVENIDO'
    size = 100
    color = blanco
    font = fuentePixel
    coord = VECTOR(MEDIO_ANCHO-190,280)
    inicio = pygame.time.get_ticks()
    tiempo = 105 

#zona de funciones

def ventana3():
    imagen(fondoVentana3)
    imagen(logoVentana3)
    mostrarTextoTTF(tituloVentana3)
    boton(botonSiguienteVent)
    temporalTextoTTF(textoTemporal3)

    if click(botonSiguienteVent):
        musicaJungle3.stop()
        cave.play(-1)
        Ayudas.actual = 'ventana4'
        botonSiguienteVent.click = False