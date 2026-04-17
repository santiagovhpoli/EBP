from ayudas import *
from imagenes import *
from boton import *

#zona de variables

class fondoVentana4:
    size = VECTOR(ANCHO, ALTO)
    coord = VECTOR(0,0)
    archivo = pygame.image.load(fondoSalida).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

class logoVentana4:
    size = VECTOR(180,180)
    coord = VECTOR(MEDIO_ANCHO-90,ALTO-200)
    archivo = pygame.image.load(logoPrincipal).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

'''
class tituloVentana4:
    texto = 'Cruce Salvaje'
    size = 100
    color = blanco
    font = fuentePixel
    coord = VECTOR(MEDIO_ANCHO-220,10)
'''

class tituloVentana4Par:
    texto = 'Cruce Salvaje'
    size = 100
    color = blanco
    font = fuentePixel
    coord = VECTOR(MEDIO_ANCHO-220,10)
    parpadeando = True
    parpadear = pygame.USEREVENT + 1
    pygame.time.set_timer(parpadear,800)

class imagenLoro:
    size = VECTOR(300,300)
    coord = VECTOR(MEDIO_ANCHO-140,70)
    archivo = pygame.image.load(loroVolando).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0


class botonVentana1:
    boton = None
    click = False
    texto = 'Ventana 1'
    font = simsun
    fontSize = 20
    colorInactivo = gris
    colorActivo = negro
    colorTexto = blanco
    coord = VECTOR(50,100)
    size = VECTOR(200,50)
    borde = False
    tipo = 'system' # 'ttf'

'''
class botonSiguienteVent4:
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

'''
class usuario:
    texto = ''
    size = 30
    color = blanco
    font = simsun
    coord = VECTOR(1100,20)

#zona de funciones

def ventana5():
    imagen(fondoVentana4)
    imagen(logoVentana4)
    #mostrarTextoTTF(tituloVentana4)
    intermitenteTextoTTF(tituloVentana4Par)
    imagen(imagenLoro)


    boton(botonVentana1)
    #boton(botonSiguienteVent4)

    if click(botonVentana1):
        musicaEpica.stop()
        musicaJungle2.play(-1)
        Ayudas.actual = 'ventana1'
        Ayudas.usuario = ''
        botonVentana1.click = False

    usuario.texto = 'Usuario: ' + Ayudas.usuario
    mostrarTextoSistema(usuario)

'''
    if click(botonSiguienteVent4):
        musicaEpica.stop()
        Ayudas.actual = 'ventana5'
        botonSiguienteVent4.click = False
'''