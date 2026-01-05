from collections import Counter

class LectorDoc:
    def __init__ (self, ruta_achivo):
        self.ruta_archivo = ruta_achivo
    
    def leer_contenido(self):
        try:
                with open (self.ruta_archivo, 'r', encoding='utf-8') as archivo:
                    fuente = archivo.read()
                    return fuente
        except AttributeError:
            print ("Selecione un archivo de texto")
        except OSError:
            print ("Selecione un archivo de texto")
        except FileNotFoundError:
            print ("Selecione un archivo de texto")

class Procesador:
    def __init__(self, texto_crudo):
        self.texto_crudo = texto_crudo

    def convertir_min(self):
        self.txt_min =  self.texto_crudo.lower()
        return self.txt_min
    
    def quitar_acento(self):
       self.txt_sin_acento = self.txt_min.replace('á', 'a').replace('é','e').replace('í','i').replace('ó','o').replace('ú','u')
       return self.txt_sin_acento
    
    def elim_stop_word(self):
        listas_palabras_eliminar = {"!","¡", "?", "¿","@","el", "la", "lo", "los", "las", "un", "una", "unos", "unas", "al", "del", "a", "ante", "bajo", "cabe", "con", "contra", "de", "desde", "durante", "en", "entre", "hacia", "hasta", "mediante", "para", "por", "según", "sin", "so", "sobre", "tras", "yo", "me", "mi", "conmigo", "tú", "te", "ti", "contigo", "usted", "él", "ella", "se", "consigo", "le", "ello", "nosotros", "nos", "nosotras", "vosotros", "vosotras", "os", "ustedes", "ellos", "ellas", "les", "sí", "que", "y",".",",",":",";","1","2","3","4","5","6","7","8","9","0"}
        self.txt_lista = self.txt_sin_acento.split()
        self.txt_final = [p for p in self.txt_lista if p not in listas_palabras_eliminar]
        self.txto_final_2 = " ".join(self.txt_final)
        return self.txto_final_2

class Anlizador:
    def __init__(self,texto_limpio):
        self.text_limpio = texto_limpio

    def contador_palabras(self):
        self.contador = Counter(self.text_limpio.split())
        return (self.contador)

    def categoriza_palabras(self):
        self.positivo = {
    "genial","excelente","buenisimo","copado","crack","idolo","maquina","fiera","espectacular",
    "increible","perfecto","optimo","maravilla","maravilloso","joya","lindo","hermoso","bello",
    "capo","genio","genia","exito","afortunado","alegre","feliz","gracias","agradecido","brillante",
    "tremendo","impecable","valioso","util","recomendado","master","ganador","triunfo","logro",
    "super","hiper","mega","impresionante","sublime","magico","unico","especial","amor","cariño",
    "abrazo","beso","fenomeno","calidad","distinto","fresco","nuevo","interesante","divertido",
    "gracioso","risa","buenisima","lindisimo","facil","practico","rapido","efectivo","eficiente",
    "profesional","serio","honesto","transparente","humilde","fabuloso","magnifico","precioso",
    "notable","destacado","exitoso","premiado","firme","seguro","confiable","leal","noble","puro",
    "sincero","justo","integro","valiente","audaz","osado","productivo","rentable","accesible",
    "comodo","placer","gozo","alegria","sonrisa","entretenido","agradable","dulce","suave",
    "claro","limpio","ordenado","prolijo","estetico","lujo","excelencia","asombroso","tesoro",
    "oro","joyita","nivel","estilo","clase","onda","buenaonda","energia","luz","brillo",
    "inteligente","sabio","maestro","referente","campeon","animado","aplauso","arte","autentico",
    "avance","bendicion","bienvenido","bondad","bravo","carisma","celebrado","cima","colosal",
    "compasion","confianza","contento","cordial","creativo","dedicado","deleite","divino","educado",
    "ejemplar","elogio","emocionante","empatico","encanto","entusiasmo","epico","equilibrio",
    "esperanza","esplendido","estima","euforia","excelso","experto","exquisito","extraordinario",
    "facilidad","fan","fascinado","favorito","fe","felicidad","fenomenal","festivo","fidelidad",
    "figura","fino","flama","flor","fortuna","fraternidad","fulgor","futuro","galan","ganancia",
    "gloria","gracia","grato","habilidad","heroico","honor","honra","ilusion","ilustre","inmenso",
    "invicto","magia","magnanimidad","majestuoso","mitico","motivacion","motivador","natural",
    "nobleza","novedad","novedoso","optimismo","orgullo","original","paciencia","pasion","paz",
    "perfeccion","perseverancia","pionero","plenitud","plus","poderoso","poesia","popular",
    "potente","prestigio","privilegio","proeza","progreso","promesa","prosperidad","pulido",
    "querible","querido","razonable","realce","recompensa","reconocimiento","recreativo",
    "reluciente","renombre","respeto","respetuoso","resplandor","resultado","revolucion",
    "riqueza","romantico","sabiduria","sabroso","salud","saludable","saludo","sano","satisfaccion",
    "satisfecho","seguridad","sensacional","sensatez","serenidad","simpatia","simpatico",
    "sinceridad","sobrio","solido","sorprendente","suceso","talento","temple","teson","triunfador",
    "vibrante","victoria","vigor","vital","voluntad","vision","vocacion","valorado","virtuoso",


    "piola","zarpado","de10","deprimera","groso","joyita","fachero","potente","recontra",
    "barbaro","macanudo","pulenta","repiola","una-masa","lujazo","copadisimo","especta",
    "buenardo","fino","cracktotal","nivelazo","capisimo","recheto","rebueno",


    "❤️","😍","🙌","👏","🔥","🚀","✨","✅","🤩","🥰","🥳","🎉","💪","💯","💎",
    "⭐","🌟","🔝","☀️","🌈","🎈","😀","😃","😄","😁","😆","😊","🙂","😎",
    "👌","🤙","👍","🫶","🎊","🌞","🌻","🌸","🍀","🏆","🥇","🎯","🎵","🎶"
}

        self.negativo = {
    "malo","pesimo","horrible","feo","aburrido","triste","malisimo","desastre","fallo",
    "error","decepcion","decepcionante","pobre","escaso","lento","caro","dificil","complicado",
    "asco","asqueroso","sucio","roto","fallido","inutil","vacio","falso","mentira",
    "engaño","estafa","carisimo","miseria","dolor","pena","lastima","flojo","debil",
    "amargo","veneno","toxico","daño","perjuicio","peligro","riesgo","oscuro","turbio",
    "queja","reclamo","hartazgo","harto","cansado","agobiado","insoportable","infumable",
    "pesado","denso","insipido","berreta","ordinario","mediocre","comun","corriente",
    "vulgar","aspero","frio","distante","olvido","abandono","soledad","miedo","temor",
    "asustado","deficit","falta","ausencia","malestar","incomodo","molesto","ruido",
    "caos","lio","problema","fatal","funesto","nefasto","terrible","espantoso","atroz",
    "cruel","seco","ausente","nulo","inexistente","perdido","derrotado","caido","hundido",
    "quebrado","dañado","gastado","viejo","antiguo","pasado","obsoleto","inservible",
    "torpe","fragil","limitado","corto","insuficiente","gris","tenebroso","manchado",
    "deforme","repugnante","vomitivo","hediondo","pestilente","podrido","corrupto",
    "malvado","perverso","nocivo","venenoso","agrio","penoso","lamentable","angustia",
    "terror","panico","susto","preocupante","grave","critico","peligroso","arriesgado",
    "dudoso","incierto","engañoso","robo","fraude","tongo","desperdicio","ruina",
    "fracaso","agotado","alarma","amargado","amenazante","angustiante","antipatico",
    "apatia","apesta","apestoso","apuro","arrepentido","atraso","avergonzado","bajeza",
    "bardo","bochorno","bodrio","bronca","burdo","calamidad","cansancio","carencia",
    "castigo","catastrofe","censura","chamuyo","chantada","chasco","choque","clavo",
    "cobarde","coima","colera","conflicto","confusion","contaminado","contradiccion",
    "corrupcion","crisis","culpa","culpable","decadencia","defecto","defectuoso",
    "degradante","demora","denigrante","denuncia","depresion","desabrido","desacuerdo",
    "desagradable","desaliento","desamparo","desanimo","desaprobado","desarreglo",
    "desatendido","descalabro","descalificado","desconfiado","desconfianza","desconsuelo",
    "descontrol","descuido","desdicha","desempleo","desencanto","desesperacion",
    "desesperado","desfavorable","desgracia","desidia","desilusion","desinteres",
    "desleal","desliz","deslucido","desmejora","desmoralizado","desnutrido","desolacion",
    "desolado","desorden","desorientado","despido","despilfarro","desprecio",
    "desprestigio","desprolijo","destruccion","destruido","desventaja","deterioro",
    "detestable","deuda","devaluacion","diabolico","dificultad","difuso","dilema",
    "discordia","disgusto","disparate","distorsion","disturbio","division","drama",
    "dramatico","droga","duda","eclipsado","egoista","embrollo","emergencia","empate",

    "fulero","choto","berretin","pedorro","desabrido","re-malo","malardo","re-pesado",
    "bajon","bajoneado","clavado","embole","plomo","fiero","fulacho","hecho-bolsa",
    "recontra-malo","malon","trancado","turbina","oscurote","quemado","pinchado",

    "👎","❌","😢","😭","😡","😠","😤","😰","😞","💔","📉","🥀",
    "🌫️","⛈️","🔇","📴","🚫","⚠️","😕","☹️","🙁","😖","😫","😩",
    "🥺","😣","😟","🫤","🟥","⬇️"
}


        self.neutro = {
    "comentario", "post", "video", "foto", "imagen", "perfil", "usuario", "cuenta", "publicacion", "historia", "estado", "feed", "hashtag", "etiqueta", "link", "enlace", "url", "pagina", "noticia", "tema", "asunto", "cosa", "parte", "lado", "dia", "hoy", "ayer", "mañana", "noche", "semana", "mes", "año", "momento", "tiempo", "hora", "ahora", "despues", "antes", "mientras", "cuando", "donde", "aca", "alla", "ahi", "lugar", "ciudad", "pais", "argentina", "mundo", "gente", "persona", "alguien", "nadie", "todos", "algunos", "otros", "grupo", "equipo", "publico", "ver", "mirar", "leer", "escribir", "decir", "hablar", "poner", "saber", "tener", "hacer", "ir", "venir", "salir", "quedar", "pasar", "uno", "dos", "tres", "varios", "muchos", "pocos", "todo", "nada", "algo", "cada", "otro", "mismo", "otro", "celular", "pantalla", "app", "red", "internet", "clic", "click", "abrir", "cerrar", "subir", "bajar", "arriba", "abajo", "izquierda", "derecha", "centro", "che", "dale", "bueno", "ok", "listo", "tipo", "onda", "capaz", "talvez", "quizas", "ponele", "masomenos", "viste", "entonces", "porque", "aunque", "entender", "explicar", "mostrar", "pregunta", "respuesta", "idea", "opinion", "dato", "info", "informacion", "ejemplo", "caso", "manera", "forma", "modo", "hecho", "realidad", "version", "numero", "cantidad", "lista", "serie", "canal", "plataforma", "sitio", "fuente", "referencia", "mensaje", "texto", "palabra", "frase", "contenido", "archivo", "documento", "nota"


    "😐","😶","🤔","🧐","🤷","🤷‍♂️","🤷‍♀️","💬","👤","👥",
    "📅","📌","📎","📁","📂","📄","📊","📈","📉","📱",
    "💻","🖥️","⌨️","🖱️","🗂️","📝","🔍","🔗","⚙️","🧾"
}


        self.hater = {
    "envidia","envidioso","resentido","resentimiento","fracasado","fracaso","odiador",
    "odio","hater","basura","asco","asquito","humo","vendehumo","fantasma","payaso",
    "ridiculo","patetico","acomodado","tongo","fraude","mentira","falso","careta",
    "careton","vendido","interesado","trepador","mediocre","nadie","infeliz",
    "amargo","amargado","veneno","malaleche","vago","ñoqui","mantenido","parasito",
    "inservible","sobras","mugre","rata","lacra","escoria","despojo","soberbio",
    "creido","agrandado","insoportable","insulso","hueco","vacio","ignorante",
    "burro","bestia","bruto","estupidez","idiotez","pavada","gil","otario",
    "lastima","pena","olvidado","caido","hundido","muerto","nefasto","siniestro",
    "grasa","groncho","berreta","trucho","berretada","copia","plagio","imitacion",
    "rabia","furia","ira","desprecio","repulsion","rechazo","burla","ironia",
    "sarcasmo","cinismo","hipocresia","falsedad","engaño","traicion","toxico",
    "malaonda","celoso","codicioso","ambicioso","oportunista","materialista",
    "superficial","limitado","animal","salvaje","atrasado","antiguo","pasado",
    "perdedor","derrotado","humillado","pisoteado","desperdicio","plaga","virus",
    "bacteria","garrapata","sanguijuela","cucaracha","gusano","larva","suciedad",
    "mancha","error","fallo","defecto","problema","caos","ruina","quiebra",
    "barrera","obstaculo","freno","lentitud","torpeza","inutilidad","gansada",
    "verguenza","pobreza","miseria","adefesio","amargo","arrastrado","arruinado",
    "bajeza","bananero","bobo","bodrio","bot","bulto","canalla","carancho",
    "carton","chanta","chamuyero","chicanero","ciruja","cloaca","cobarde",
    "comodo","complice","concheto","corrupto","decadente","delirante","demagogo",
    "denso","demente","desagradecido","detestable","dinosaurio","doblecara",
    "egocentrico","egoista","engendro","enroscado","escombro","esperpento",
    "estafador","estorbo","fachero","fantoche","farsante","figurita","flojo",
    "frito","frustrado","fulero","fumado","gato","gilada","hediondo","hipocrita",
    "humo","infame","ingenuo","inoperante","insignificante","insipido","irrelevante",
    "irresponsable","jactancioso","judas","ladron","lamentable","lastre","lento",
    "letrina","limosna","liviano","loco","locura","mafioso","malandra","maldad",
    "malicioso","malparado","malquerido",

    "agrandado","creido","fantasma","pedorro","papanatas","bolaceo","chamuyo",
    "humo","vendido","careta","tribunero","figureti","payasesco","cascote",
    "mufa","salame","sombra","cuentero","versero","pirulo","panqueque",
    "chanta","fanfarron","gilastro","agrandete","bocon",

    "🤡","🙄","🤨","😒","😏","🤦","🤦‍♂️","🤦‍♀️","🥱","👻",
    "🐍","🦎","🪳","🗑️","🚮","🤥","🤢","🤮","💅","🎭",
    "😬","😑","👎","🫠"
}
        self.palabras_no_clasificadas = []

        self.ofensivo = {
    "pelotudo","pelotuda","boludo","boluda","idiota","imbecil","estupido","estupida",
    "tarado","tarada","forro","forra","mierda","basura","pajero","pajera","pajeron",
    "mogolico","retrasado","enfermo","anormal","conchudo","conchuda","garca",
    "chorro","ladron","delincuente","rata","malparido","engendro","monstruo",
    "asqueroso","repugnante","mugriento","sucio","apestoso","podrido","vago",
    "atorrante","sinverguenza","caradura","fracasado","perdedor","sorete",
    "culo","teta","pija","pito","concha","orto","ojete","ojetudo","ojetuda",
    "culiao","culiada","reculiao","puto","puta","trola","maricon","marica",
    "trolo","cornudo","hdp","maldito","maldita","infeliz","miserable","croto",
    "crota","grasa","groncho","groncha","negro","negra","villero","villera",
    "lacra","escoria","despojo","basurero","mierdero","ñoqui","mantenido",
    "parasito","inutil","inservible","estorbo","lastre","pesado","denso",
    "insoportable","infumable","vomitivo","baboso","bosta","bufarron",
    "cabron","cagon","carepija","careverga","chupaorto","chupapija",
    "chupasangre","cobarde","cojudo","culero","deforme","desgraciado",
    "facho","falopero","gordo","inmundo","joputa","malcogido","malnacido",
    "malrayo","mamerto","maraco","mierdero","mojon","mongolico","mongolo",
    "morralla","muerto","naco","nazi","ñero","palurdo","payaso","pendejo",
    "pendeja","perra","perro","pervertido","pichula","pingo","pirobo",
    "pollera","puerco","puerca","putazo","putita","ramera","retardado",
    "sarnoso","soplapollas","tonto","tonta","traidor","traidora",

    "bolastriste","pelagatos","muerto-de-hambre","cara-de-verga","cara-de-pija",
    "cara-de-orto","pancho","salame","zapallo","papanatas","gil","gilastro",
    "otario","papafrita","bolacero","pavote","panoli","pelandruna","pelandruno",
    "mamarracho","cascote","crotaje","bagayo","mufa","bostero","amargo",

    "🖕","🖕🏻","🖕🏼","🖕🏽","🖕🏾","🖕🏿",
    "🤬","💩","👹","👺","💀","🔪","🔫","💣",
    "🥊","🤮","😈","😡","👊","⚰️","☠️"
}


        self.constructivo = {
    "sugerencia","aporte","idea","mejorar","mejora","podrias","deberias","recomiendo",
    "recomendacion","consejo","tip","ayuda","fijate","mira","chequea","probar",
    "intentar","cambiar","ajustar","corregir","detalle","observacion","feedback",
    "opinion","perspectiva","oportunidad","crecer","crecimiento","potencial",
    "desarrollo","evolucion","camino","guia","pauta","ejemplo","modelo","referencia",
    "base","fundamento","logica","coherencia","orden","limpieza","estetica","diseño",
    "audio","sonido","luz","iluminacion","camara","edicion","ritmo","duracion",
    "breve","conciso","claro","explicacion","entender","comprension","didactico",
    "enseñar","aprender","practica","ejercicio","prueba","resultado","analisis",
    "estudio","investigacion","dato","estadistica","grafico","visual","imagen",
    "color","fuente","letra","titulo","miniatura","gancho","interes","atencion",
    "publico","audiencia","objetivo","meta","alternativa","opcion","posibilidad",
    "variante","arreglo","reparacion","solucion","respuesta","metodo","forma",
    "manera","modo","estilo","tecnica","procedimiento","proceso","sistema",
    "estructura","pilar","apoyo","soporte","colaboracion","cooperacion","equipo",
    "comunidad","vinculo","conexion","creacion","plan","proyecto","proposito",
    "avance","progreso","perfeccion","calidad","valor","utilidad","importancia",
    "relevancia","criterio","revision","chequeo","control","ensayo","tarea",
    "trabajo","esfuerzo","dedicacion","tiempo","cuidado","pulido","directo",
    "simple","facil","aclaracion","actualizacion","adaptacion","ampliacion",
    "aprendizaje","argumento","armonia","articulacion","asistencia","balance",
    "beneficio","busqueda","capacidad","certeza","claridad","comunicacion",
    "concepto","conclusion","consistencia","continuidad","contribucion",
    "correccion","cortesia","creatividad","decision","definicion","demostracion",
    "desafio","dialogo","direccion","disciplina","disposicion","documentacion",
    "educacion","eficacia","eficiencia","ejecucion","elaboracion","eleccion",
    "enfoque","entendimiento","equilibrio","evaluacion","evidencia","exactitud",
    "experiencia","experimento","explicacion","exploracion","exposicion",
    "extension","factor","firmeza","flujo","foco","fomento","formacion",
    "funcion","funcionalidad","gestion","guia","habilidad","habito","hallazgo",
    "herramienta","hipotesis","impacto","implicacion","impresion","innovacion",
    "integracion","interpretacion","justificacion","metrica","metodologia",
    "objetividad","optimizacion","organizacion","planificacion","precision",
    "prioridad","propuesta","razonamiento","refinamiento","regla","resolucion",
    "seguimiento","sintesis","soporte","supervision","sustento","teoria",
    "validacion","verificacion","vision",

    "dale","ponele","quizas","capaz","podria","habria","sumaria","aportaria",
    "mejoraria","revisaria","ordenaria","puliria","simplificaria","agregaria",
    "sacaria","acomodaria","equilibraria","reforzaria","corregiria",

    "💡","📝","🛠️","📈","🔍","🏗️","🧠","🎯","🤝","⚙️",
    "📚","📖","🧐","🧪","🎨","🧩","⚖️","📢","📣","💬"
}

        
        self.puntuacion_categorias= {
            "Positivo": 0,
            "Negativo": 0,
            "Neutro": 0,
            "Hater": 0,
            "Ofensivo": 0,
            "Constructivo":0,
        }
        for p, frecuencia in self.contador.items():
            if p in self.ofensivo:
                self.puntuacion_categorias ["Ofensivo"] += frecuencia
            elif p in self.hater:
                self.puntuacion_categorias ["Hater"] += frecuencia
            elif p in self.negativo:
                self.puntuacion_categorias ["Negativo"] += frecuencia
            elif p in self.constructivo:
                self.puntuacion_categorias ["Constructivo"] += frecuencia
            elif p in self.positivo:
                self.puntuacion_categorias ["Positivo"] += frecuencia
            elif p in self.neutro:
                self.puntuacion_categorias ["Neutro"] += frecuencia
            else:
                self.palabras_no_clasificadas.append((p, frecuencia))
        self.suma = sum(self.puntuacion_categorias.values())
        return self.puntuacion_categorias, self.suma

