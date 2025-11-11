# procesos_individuales.py
import multiprocessing as mp
import time, os

def procesar_imagen(nombre_imagen, q_resultados, q_progreso):
    """Simula el procesamiento de una imagen en un PROCESO."""
    print(f"Procesando {nombre_imagen} en PID {os.getpid()}")
    tiempo_procesamiento = len(nombre_imagen) * 0.2
    time.sleep(tiempo_procesamiento)
    tamaño_resultante = len(nombre_imagen) * 100
    q_resultados.put((nombre_imagen, tamaño_resultante))
    q_progreso.put(1)  # avanza 1 unidad en la barra

def barra_progreso(total, q_progreso):
    procesadas = 0
    while procesadas < total:
        q_progreso.get()  # bloquea hasta que llegue un tick
        procesadas += 1
        ancho = 30
        llenos = int((procesadas/total)*ancho)
        print(f"\rProgreso: [{'#'*llenos}{'.'*(ancho-llenos)}] {procesadas}/{total}", end='', flush=True)
    print()  # salto final

def procesos_individuales():
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]

    print("Iniciando procesamiento distribuido de imágenes (PROCESOS individuales)...")
    inicio = time.time()

    q_resultados = mp.Queue()
    q_progreso  = mp.Queue()

    # Lanzar proceso de progreso
    p_bar = mp.Process(target=barra_progreso, args=(len(imagenes), q_progreso))
    p_bar.start()

    procesos = []
    for img in imagenes:
        p = mp.Process(target=procesar_imagen, args=(img, q_resultados, q_progreso))
        procesos.append(p); p.start()

    for p in procesos: p.join()
    p_bar.join()

    tiempo_total = time.time() - inicio

    # Recoger resultados
    resultados = {}
    while not q_resultados.empty():
        nombre, tam = q_resultados.get()
        resultados[nombre] = tam

    print("\nRESUMEN FINAL:")
    print(f"Imágenes procesadas: {len(resultados)}")
    print(f"Tiempo total: {tiempo_total:.2f} s")
    print(f"Tiempo secuencial estimado: {sum(len(i) for i in imagenes)*0.2:.2f} s")
    for k in imagenes:
        print(f"  {k}: {resultados[k]} KB")

if __name__ == "__main__":
    procesos_individuales()
