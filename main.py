from models import LectorDoc, Procesador, Anlizador
#define función de menú para trabajar en CLI
def menu():
    print ("Hola")
    ruta = input("Ingrese la ruta del archivo: ")
    #pone en marcha las funciones de las clases
    archivo_1 = LectorDoc(ruta)
    t = archivo_1.leer_contenido()
    tx = Procesador(t)
    #convierte a minúsculas
    tx.convertir_min()
    #quita los acentos
    tx.quitar_acento()
    #elimina stop words
    f = tx.elim_stop_word()
    fi = Anlizador(f)
    #cuenta palabras
    fi.contador_palabras()
    #categoriza según los criterios
    final = fi.categoriza_palabras()
    pond_pos = final[0]["Positivo"]
    positivo_total = 1.2 * pond_pos
    pond_neg = final[0]["Negativo"]
    negativo_total = 4.0 * pond_neg
    pond_neu = final[0]["Neutro"]
    neutro_total = 0.2 * pond_neu
    pond_hat = final[0]["Hater"]
    hater_total = 7.0 * pond_hat
    pond_ofen = final[0]["Ofensivo"]
    ofensivo_total = 10.0 * pond_ofen
    pond_cons = final[0]["Constructivo"]
    constructivo_total = pond_cons * 1.5
    


    print (f"Positivo: {positivo_total:.2f}")
    print (f"Negativo: {negativo_total:.2f}")
    print (f"Neutro: {neutro_total:.2f}")
    print (f"Hater: {hater_total:.2f}")
    print (f"Ofensivo: {ofensivo_total:.2f}")
    print (f"Constructivo: {constructivo_total:.2f} ")

menu ()

