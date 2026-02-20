#personajes
define s = Character("Simon")
define o = Character("Omar")
define l = Character("Lidia")
define n = Character("Narrador")
define d = Character("Daniel")
#literalmentes espacio
define es = Character(" ")

#variables
default puntos = 10
default lugar = ""
default comida = ""
default vacuna = False


label start:

    play music "audio/fondo.mp3" fadein 1.0

    scene bg oficina:
        size (1920, 1080)

    show omar normal at center: 
        zoom 2.0

    s "Omar es uno de esos compañeros de trabajo que siempre te apoyaba, pero en las reuniones y convivios no era muy participativo"

    s "Era algo apático con ciertas personas, no le gustaba decir cuando era su cumpleaños porque no le gustaba la mirada de las personas cuando le cantaban feliz cumpleaños. "

    s "Ni la interacción de los abrazos, ni felicitaciones, solo apreciaba realmente el cariño de algunos. "

    scene bg casa:
        size (1920, 1080)

    show pareja feliz at center: 
        zoom 2.0

    s "Cuando conoció a su actual esposa Lidia, se volvió un poco más social e incluso nuestros hijos van a la misma escuela y son amigos. Por lo tanto, desde que ellos comenzaron a convivir desde pequeños, hasta el punto de que mis hijos le dicen tío Omar."

    hide pareja feliz

    show ninos jugando at center:
        zoom 2.0

    s "En su casa parece estar más alegre. Personalmente lo considero más que un amigo, un hermano, aunque no platiquemos mucho en la oficina. "

    hide ninos jugando

    show omar fumando at center:
        zoom 2.0

    s "Es un gran tipo, aunque siempre hay algo que a mí me ha disgustado y es que fume como una chimenea. "
    
    hide omar fumando
    
    show omarysimon enfrente at center:
        zoom 2.0

    s "Llevo años diciéndole acerca de las consecuencias y proponiéndole alternativas. "

    s "Le compré un Vape que solo uso 2 semanas, porque dijo que no es la misma sensación. Siempre le compro chicles para aliviar su ansiedad, pero acaba sin funcionar. "


    hide omarysimon enfrente

    show papel informe at center: 
        yalign 0.5
    
    es " ... "   

    hide papel informe

    show lidiaysimon hablando at center:
        zoom 2.0

    s "Hoy que Lidia, me mostró el diagnóstico de Omar, uno de mis mayores miedos se volvió realidad. Es en cuestión de meses que perderé a uno de mis mejores amigos, a mi hermano. "


    hide lidiaysimon hablando
    

    s "No tengo el tiempo suficiente, ni la fuerza para despedirme. "

    menu:
        "Irte a casa":
            return

        "Ir al cuarto de Omar":
            jump ruta_cuarto


label ruta_cuarto:
    $puntos +=1
    scene bg cuarto:
        size (1920, 1080)

    s "Fui al cuarto de Omar y no había nadie, me asomé por la ventana y vi cómo el humo se esfumaba. "
    scene bg patio:
        size (1920, 1080)

    show omar fumando at center: 
        zoom 2.0
    
    s "En el patio me encontré con Omar fumando y delirando, como si un juego se estuviese tratando. "

    hide omar fumando

    show omarysimon enfrente at center:
        zoom 2.0

    s "Omar, ¿vos no entendés? "

    o "Hola, buenas tardes primero. ¿Qué pasó Simon, todo bien?"

    s "Todo bien conmigo, ¿pero vos?"
    o "Yo estoy bien mano"
    s "Deja de ser tan pajero mano, Lidia me acaba de enseñar tu diagnóstico, ¿Cómo así que tenés cáncer? Todos estos años ¿no te hablé lo suficiente para que entendieras?"
    o "Mira mano, lo último que necesito es que me vengan a regañar. Si no tenés nada bueno que decir ya sabés dónde está la puerta."
    
    hide omarysimon enfrente
    show lidiaysimon hablando at center:
        zoom 2.0

    n  "Simon se despidió de Lidia amablemente diciéndole que si necesita algún tipo de ayuda, que le avise."
    hide lidiaysimon hablando

    scene bg casasimon:
        size (1920, 1080)

    show simon telefono at center:
        zoom 2.0
    n "Preocupado en su casa, llama a su primo Daniel, Doctor, para que le ayude a saber qué hacer. Daniel le da ciertas recomendaciones, pero que tome en cuenta que mientras pasa el tiempo, Omar se pondrá peor y que ya no hay nada que pueda hacer."
    hide simon telefono
    n "tres dias despues... "
    
    menu:
        "Ir a Miraflores":
            $lugar = "Miraflores"
            $puntos -= 1
            jump ruta_mall

        "Ir a Oakland":
            $lugar = "Oakland"
            $puntos += 1
            jump ruta_mall

label ruta_mall:

    if lugar == "Miraflores":
        scene bg miraflores: 
            size (1920, 1080)
    else:
        scene bg oakland:
            size (1920, 1080)

    n "Caminando en [lugar], Simon fue a comprar a McDonnals."

    scene bg mcdonals:
        size (1920, 1080)

    menu:
        "Pedir Cuarto de Libra ":
            $puntos += 1
        "Pedir una queso hamburguesas":
            $puntos -= 1


    scene bg foodcourt:
        size (1920, 1080)


    show omarylidia comiendo at right:
        zoom 2.0

    show simon normal at left:
        zoom 2.0

    n "[lugar] estaba lleno, entonces Simon estaba buscando una mesa, cuando de repente ve a Omar y Lidia."



    s "¿Qué tal cómo les va?"
    l "¿Ya encontraste lugar donde sentarte?"
    s "No…"
    l "¿Por qué no te sientas con nosotros?"
    s "¿Segura? No quisiera incomodar."
    l "No te preocupes, es una bonita coincidencia."

    hide omarylidia comiendo
    hide simon normal

    show todos comiendo at center:
        zoom 2.0

    n "Simon se sienta, pero de repente un silencio incómodo. Dice provecho y comienza a comer."
    n "Omar sigue sin dirigirle la palabra y Lidia se excusa con tener que ir al baño."
    
    hide todos comiendo

    show omarysimon comiendo at center:
        zoom 2.0

    es "  "


    menu:
        "Te comió la lengua el ratón.":
            $puntos -= 1
            o "No, es que no tengo nada que decir. Pero parece que tu si"
            s "..."
            s "¿Qué tal cómo vas?"


        "Vos qué onda, ¿Qué tal cómo vas?":
            $puntos += 1

    o "¿Cómo crees?"

    s "..."
    o "Bueno vos, mira yo te aprecio mucho pero prefiero evitar problemas. Sé que en estos últimos días fue tu cumpleaños, perdón por no decir nada."  

    s "No te preocupes, Lidia me felicitó por ti. Ella es una buena esposa, espero que la estés tratando bien. Pero bueno, dejando esos asuntos, te voy a contar un chisme de la oficina, ya que no has ido."

    o" Espero que tampoco me estén esperando, porque ya presenté mi carta de renuncia. "

    s "Bueno, pero siguiendo con el chisme. ¿Sabías que la secretaría de Don José se metió con Esteban...? "

    n "Ese día se reconciliaron a pesar de no haberse pedido disculpas uno al otro. Por lo tanto, las cosas los siguientes días siguieron como “siempre”. "

    n "Simon, seguía preocupado por la situación de Omar, pero sabía que hablar de ello no lo llevaría a ningún lugar, solo lo haría sentir peor. "


    hide omarysimon comiendo

    scene bg casasimon:
        size (1920, 1080)

    show simon telefono at center:
        zoom 2.0

    d "Hola Simon ¿cómo vas?"

    s "Bien, bien ¿y tú qué tal, Daniel? "
    
    d "Yo también, todo bien. "
    d "Fíjate que te quería contar algo que podría interesarte, pero necesito que guardes mucha discreción. "

    s "Contame"

    d "Es que, aquí en el laboratorio creen haber creado una medicina para el cáncer pulmonar en estado final." 
    s "..."
    d "Aún no se ha aprobado, porque ya sabes que hay un montón de políticas y procesos para eso. "
    d "Pero sirvió para la prueba de ratas y solo para una persona. Mira, te puedo dar un poco para Omar y mantenemos todo eso debajo del agua. "
    d "Y es que los procesos se tardan mucho y si se llega a aceptar, ya va a ser muy tarde para que Omar siga con nosotros. "
    d "Entonces, te quería ayudar, porque sé que Omar es muy importante para ti y yo también le tengo aprecio.  "


    menu: 
        "Rechazar la oferta de medicina":
            $puntos -= 1
            jump rechazar_medicina

        "Aceptar la oferta de medicina":
            $puntos += 1

            jump aceptar_medicina
    
label rechazar_medicina:
    s "No, se que tendra ese Daniel en la cabeza, seguramente ya estaba muy bolo"
    s "Mejor, ya me voy a ir a Domir"
    with fade
    jump ruta_final

label aceptar_medicina: 

    $vacuna = True

    scene bg cayala:
        size (1920, 1080)

    show simon normal at left:
        zoom 2.0

    show daniel normal at right:
        zoom 2.0

    
    n "Simon se reunió con Daniel en el jardín de Cayalá. Ambos fueron cautelosos, tratando de no llamar la atención en lo más mínimo. "
    n "Daniel guardó el frasco en la muestra con una caja envuelta en papel de regalo. De esta manera nadie sospecharía. "
    n "Simon quiso saber más acerca de la cura, pero Daniel le dijo que no era el mejor lugar para hablar. "
    n "Por otro lado, tampoco se sentía completamente seguro de si funcionara, temía que en lugar de mejorar empeorara, sentía que era una apuesta a ciegas. "
    n "Además, no sabía si Omar estaría de acuerdo con la idea. Aun así, escogía aferrarse a esa esperanza de que Omar estuviera por un tiempo más. "
    
    s "Vos Daniel, de verdad te lo agradezco"
    d "No hay de qué, espero que todo salga bien."

    scene bg trafico:
        size (1920, 1080)

    n "No pudo aguantar la emoción y esa misma tarde fue a la casa de Omar, aunque claro, primero que tuvo que soportar 5 horas de tráfico porque Omar vivía en Carretera al Salvador y él en Mixco. "

    scene bg casaomarnoche:
        size (1920, 1080)

    n "Acabó llegando a las 9:30 de la noche."

    show simon normal at right:
        zoom 2.0

    show lidia left at left:
        zoom 2.0

    n "Lidia lo recibió porque Omar ya estaba durmiendo."

    l "Se está cansando más rápido. Es como si ya no quisiera batallar. Nos dijeron que sería normal, ¿quién se va a contentar con esa noticia? "

    s "Mira Lidia. Hoy hablé con alguien, no te puedo decir mucho porque es información confidencial, ya sabes cómo es la cosa, ¿va? La cuestión es que me dio esto"

    hide simon normal
    hide lidia left 

    show vacuna cura at center:
        zoom 2.0

    hide vacuna cura

    show simon normal at right:
        zoom 2.0

    show lidia left at left:
        zoom 2.0

    l "¿Y eso qué es? "

    s "Es una cura para el cáncer que tiene Omar. Funcionó en ratones y en un humano. Es de una farmacéutica. Ya está listo como tal, pero el proceso para sacarla a la venta es muy lento, para ese entonces capaz Omar... "
    l "¿Te estás escuchando, Simon? ¿Cómo vas a creer que esa casaca es cierta? Que de un día para otro existe justo la cura de justo la enfermedad que le dio a Omar. Mira yo sé que duele, pero tampoco es para inventarse esas tonteras. "
    s "Te juro que es verdad, Lidia. Por favor, créeme. Puede funcionar. "
    l "Yo creo que estás mal, pero si querés pasar sos bienvenido. No sé cómo pudiste venirte con este tráfico. "
    s "Gracias. "

    n "Simon se quedó en la casa un rato, Lidia le ofreció té y un pedazo de rosca vienesa de la San Martín. "
    n "Al cabo de un rato empezaron a charlar de otros temas, de los recuerdos en la universidad, de cómo antes las cosas eran más baratas. De lo preocupante que se veía el futuro... Cuando dieron las 11:00 pm. "


    s "Bueno, ya es hora de irme"
    l  "Sí, ya es tarde. Maneja con cuidado, por favor"

    s "por favor, Lidia, pensá en la cura, puede servir"

    l "..."

    hide lidia left
    hide simon normal

    scene bg puertacasa:
        size (1920, 1080)

    show simon normal at center:
        zoom 2.0

    n "Al siguiente día volvió a visitar a la familia, pero nadie le abrió la puerta. Supuso que habían salido. Lo cual de cierta manera le alegró porque entonces sabía que de alguna manera había tenido contacto con la sociedad.  "

    scene bg casa: 
        size (1920, 1080)

    show amigos jugando at center:
        zoom 2.0


    
    n "Hasta el tercer día, Simon se reencontró con Omar. Lo notó más alegre, jugaron unas partidas de ajedrez y estuvieron platicando toda la tarde. Parecía como si hubiesen vuelto a los tiempos de antes.  "
    

    n "Los días empezaron a avanzar y Simon cada vez frecuentaba más la casa de Omar. Nunca volvió a hablar de la vacuna con Lidia, supuso que la mejoría de su amigo se debía a eso, para él era algo obvio que ni siquiera hacía falta mencionar."

    n "Simon empezó a ayudar en algunos deberes de la casa de Omar, ya que a él no le quedaban tantas fuerzas para ciertas tareas, cosas como arreglar un mueble, revisar algunas partes de la casa y demás."
    n "Todo empezaba a salir mejor para ambos, aunque muy en el fondo, Omar aún tenía miedo, pues no sabía hasta dónde esa vacuna iba a funcionar."


    hide amigos jugando


    show simon telefono at center:
        zoom 2.0

    n "Llamó de nuevo a Daniel, su primo, pero no le contestó, siempre le marcaba a buzón, lo cual le pareció raro y preocupante, aunque tampoco quiso sobrepensarlo tanto."


    show simon normal at right:
        zoom 2.0

    show omar normal at left:
        zoom 2.0

     

    s "Omar, ¿qué estás haciendo? "
    o "Cambiando este foco que ya estaba raro. "
    s "Nombre, si ese estaba bueno. Bájate de ahí, te vas a caer y te puede pasar algo, peor con el estado tan delicado que andas.  "
    hide simon normal 
    hide omar normal 

    show omarysimon enfrente at center:
        zoom 2.0

    
    o "¿Delicado yo? "
    s "Vos sos al que hay cuidar, pero no te preocupes. Ya estuvo.  "
    o "Simon, la lámpara está igual. No está rara, el raro sos vos. "
    s "¿Qué? "
    o "El raro sos vos, la lámpara no está mal. "

    hide omarysimon enfrente

    jump ruta_final

label ruta_final:
    show simon normal at center:
        zoom 2.0

    n "Simon empezó a escuchar un montón de ruido, como muchas voces gritando su nombre al mismo tiempo, pero en medio de todas había una que tenía muy clara: Lidia. "
    
    hide simon normal
    
    show simon durmiendo at right:
        zoom 2.0

    show lidia left at left:
        zoom 2.0
        xalign -0.5
    n "Cada vez se escuchaba más y más fuerte hasta que repentinamente se despertó, estaba en el sofá de la casa de Omar. "


    l "¡Simon!"
    hide simon durmiendo

    show simon normal at right:
        zoom 2.0
    s "¿Qué pasó? ¿Cómo estás, Lidia? " 
    l "Te quedaste dormido, pero ya nos vamos. Apúrate, hay que irnos, se nos hace tarde. "
    s "¿Tarde para qué? "
    l "Para la misa, de Omar. Ya ni eso haces por tu amigo, vos. "

    if vacuna:
        s "¿Omar? ¿Pero y la vacuna? "
        l "Qué vacuna, regresaste bien bolo de tu salida con Daniel. Aunque no te culpo, me imagino lo mucho que te ha de doler, pero ahí no es el camino Simon. Vamos. "

    s "Voy."
    with fade
    

    
    # Finaliza el juego:
    return
