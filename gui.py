#Importam librerias Tkinter para el desarrollo de la interfaz y  webbrowser para enlazar los link. 
import tkinter as tk
import webbrowser
from tkinter import filedialog, messagebox
from models import LectorDoc, Procesador, Anlizador


ruta_final = ""


#define funcion de seleccion archivo
def seleccionar_archivo():
    ruta_archivo = filedialog.askopenfilename(
        title = "Seleccione",
        filetypes= (("Archivos de texto", "*.csv"),("Todos los archivos", "*"))
        )
    if ruta_archivo:
        print (f"Ruta de Archivo Seleccionado: {ruta_archivo}")
        label_n_archivo.config(text=f"Archivo Seleccionado: {ruta_archivo}")
        global ruta_final
        ruta_final = ruta_archivo
    else:
        print ("No se selecciono ningún archivo")

#define funcion de procesamiento a partir de los modelos 
def procesamiento():
    if not ruta_final:
        messagebox.showwarning("Atención", "Por favor, seleccione un archivo antes de analizar.")
        return
    try:
        archivo_1 = LectorDoc(ruta_final)
        t = archivo_1.leer_contenido()
        tx = Procesador(t)
        tx.convertir_min()
        tx.quitar_acento()
        f = tx.elim_stop_word()
        fi = Anlizador(f)
        fi.contador_palabras()
        final = fi.categoriza_palabras()
        print (final)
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
        reporte_texto = (
        f"RESUMEN PONDERADO\n"
        f"😊 Positivo: {positivo_total:.2f} pts\n"
        f"😠 Negativo: {negativo_total:.2f} pts\n"
        f"⭕ Ofensivo: {ofensivo_total:.2f} pts\n"
        f"😡 Hater: {hater_total:.2f} pts\n"
        f"😐 Neutro: {neutro_total:.2f} pts\n"
        f"👍 Constructivo: {constructivo_total:.2f} pts\n"
        )
        label_reporte_texto.config(text=reporte_texto)
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un problema inesperado: {e}")

#define enlace
def abrir_link():
    webbrowser.open_new("https://www.linkedin.com/in/alvaro-f-r-120462292/")

#define la ventana de Tk como ventana
ventana = tk.Tk()
#titulo de la ventana
ventana.title("Analizador de Sentimientos en Comentarios")
#icono de ventana
foto_icono = tk.PhotoImage(file="icono.png")
ventana.iconphoto(False, foto_icono)
#dimension de la ventana
ventana.geometry("700x500")
#label para texto estatico
label_titulo = tk.Label(ventana,text="Seleccione el archivo con extensión '.csv' a analizar")
label_titulo.pack(pady=10)
#crea el botón de seleccion de archivos con la función de seleccionar archivo
boton_abrir = tk.Button(ventana, text= "Abrir Archivo", command=seleccionar_archivo)
boton_abrir.pack(pady = 10)
#estado_archivo
label_n_archivo = tk.Label(ventana,text="Ruta de Archivo Seleccionado: --")
label_n_archivo.pack(pady=10)
#crea variable de botón analizar
boton_analizar = tk.Button(ventana, text = "Analizar", command=procesamiento)
boton_analizar.pack(pady=10)
#crea el texto del reporte final
label_reporte_texto = tk.Label(ventana,text ="", justify="left", font =("Segoe UI Symbol",10))
label_reporte_texto.pack(pady=10)
label_autor = tk.Label(ventana,text="Álvaro F.R", font =("Arial",10))
label_autor.pack(pady=10)
boton_enlace = tk.Button(ventana, text="Linkedin", command=abrir_link, relief="flat", cursor="hand2", fg="blue", font=("Helvetica", 9, "underline"))
boton_enlace.pack(pady=1, padx=20)

ventana.mainloop()
