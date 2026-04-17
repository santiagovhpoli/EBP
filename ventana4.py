from ayudas import *
from imagenes import *
from boton import *
from entradaTexto import *
from emergente import *

#zona de variables

class fondoVentana5:
    size = VECTOR(ANCHO, ALTO)
    coord = VECTOR(0,0)
    archivo = pygame.image.load(fondoPasaje).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

class logoVentana5:
    size = VECTOR(180,180)
    coord = VECTOR(MEDIO_ANCHO-90,ALTO-200)
    archivo = pygame.image.load(logoPrincipal).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

class tituloVentana5Par:
    texto = 'Cruce Salvaje'
    size = 100
    color = blanco
    font = fuentePixel
    coord = VECTOR(MEDIO_ANCHO-220,10)
    parpadeando = True
    parpadear = pygame.USEREVENT + 1
    pygame.time.set_timer(parpadear,800)

class botonVentanaAnt5:
    boton = None
    click = False
    texto = 'Ventana Anterior'
    font = simsun
    fontSize = 20
    colorInactivo = gris
    colorActivo = negro
    colorTexto = blanco
    coord = VECTOR(50,100)
    size = VECTOR(200,50)
    borde = False
    tipo = 'system' # 'ttf'

class ingresarUsuario:
    entrada = None
    click = False
    texto = ''
    cursor = True
    font = simsun
    fontSize = 20
    colorInactivo = blanco
    colorActivo = gris
    eventoCursor = pygame.USEREVENT + 1
    pygame.time.set_timer(eventoCursor,500)
    coord = VECTOR(580,400)
    size = VECTOR(200,50)
    password = False

class pedirUsuario:
    texto = 'Ingrese nombre de usuario'
    size = 50
    color = negro
    font = simsun
    coord = VECTOR(380,350)

class botonAceptar:
    boton = None
    click = False
    texto = 'Aceptar'
    font = simsun
    fontSize = 20
    colorInactivo = gris
    colorActivo = negro
    colorTexto = blanco
    coord = VECTOR(620,460)
    size = VECTOR(100,50)
    borde = False
    tipo = 'system' # 'ttf'

#zona de funciones

def ventana4():
    imagen(fondoVentana5)
    imagen(logoVentana5)
    intermitenteTextoTTF(tituloVentana5Par)

    boton(botonVentanaAnt5)

    if click(botonVentanaAnt5):
        cave.stop()
        musicaJungle3.play(-1)
        Ayudas.actual = 'ventana3'
        botonVentanaAnt5.click = False

    entrada(ingresarUsuario)
    mostrarTextoSistema(pedirUsuario)
    boton(botonAceptar)

    if click(botonAceptar):
        if ingresarUsuario.texto == '':
            Ventanaemergente.titulo = 'Usuario Inválido'
            Ventanaemergente.mensaje = 'Debes ingesar un nombre de usuario!'
            Ventanaemergente.show = True
        else:
            cave.stop()
            musicaEpica.play(-1)
            Ayudas.actual='ventana5'
            Ayudas.usuario = ingresarUsuario.texto
            resetear(ingresarUsuario)
            botonAceptar.click = False
    emergente(Ventanaemergente, botonAceptar)
            

    