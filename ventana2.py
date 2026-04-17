from ayudas import *
from imagenes import *
from ventana1 import logoPrincipal, tituloPrincipal

#zona de variables

class fondoVentana2:
    size = VECTOR(ANCHO, ALTO)
    coord = VECTOR(0,0)
    archivo = pygame.image.load(fondoRuinas).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

'''
class tituloVentana2:
    texto = 'Cruce Salvaje'
    size = 100
    color = negro
    font = fuentePixel
    coord = VECTOR(MEDIO_ANCHO-220,300)
'''
'''
class textoTemporizador:
    texto = 5
    size = 100
    color = negro
    font = fuentePixel
    coord = VECTOR(MEDIO_ANCHO-10,400)
'''
'''
class tempVentana2:
    inicio = pygame.time.get_ticks()
    duracion = 5
'''
class textoParrafo2:
    texto = ["ESTE JUEGO ES UNA PRUEBA",
             "REALIZADA EN EL MODULO",
             "ELEMENTOS BASICOS DE PROGRAMACIÓN",]
    size = 30
    color = blanco
    font = simsun
    coord = VECTOR(MEDIO_ANCHO-230,450)
    contador = 0
    velocidad = 1
    actual = 0
    linea = texto[actual]
    listo = False

'''
class textoParrafoMaquina:
    texto = ['ESTE PARRAFO',
             'ES UNA PRUEBA',
             'DE TEXTO LARGO',
             'CON EFECTO TIPO',
             'MAQUINA DE ESCRIBIR']
    size = 30
    color = blanco
    font = simsun
    coord = VECTOR(MEDIO_ANCHO-230,650)
    contador = 0
    velocidad = 1
    actual = 0
    linea = texto[actual]
    listo = False
'''

#zona de funciones

def ventana2():
    imagen(fondoVentana2)
    imagen(logoPrincipal)
    mostrarTextoTTF(tituloPrincipal)
    mostrarTextoLargoSistema(textoParrafo2)
    #mostrarTextoSistemaMaquinaDeEscribir(textoParrafoMaquina)

    tiempo_actual = pygame.time.get_ticks()
    tiempo_transcurrido = (tiempo_actual - Temporizador.inicio) // 1000

    tiempo_restante = max(Temporizador.duracion - tiempo_transcurrido, 0)

    if tiempo_restante == 0:
        musicaJungle.stop()
        musicaJungle3.play(-1)
        Ayudas.actual = 'ventana3'
    #relojTemporizador(textoTemporizador)
    