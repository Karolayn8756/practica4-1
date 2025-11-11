# hilos_version.py
import threading, time, os

def procesar_imagen_hilo(nombre_imagen, resultados, lock, progreso):
    """Simula procesamiento con HILOS."""
    # os.getpid() es el mismo para todos los hilos; cambia el ident del hilo
    print(f"Hilo -> {nombre_imagen} en Thread {threading.get_ident()} (PID {os.getpid()})")
    time.sleep(len(nombre_imagen)*0.2)
    tamaño = len(nombre_imagen)*100
    with lock:
        resultados[nombre_imagen] = tamaño
        progreso["done"] += 1
        total = progreso["total"]
        ancho = 30
        llenos = int((progreso["done"]/total)*ancho)
        print(f"\rProgreso: [{'#'*llenos}{'.'*(ancho-llenos)}] {progreso['done']}/{total}", end='', flush=True)

def hilos_version():
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]

    print("Procesamiento con HILOS...")
    inicio = time.time()

    resultados = {}
    lock = threading.Lock()
    progreso = {"done": 0, "total": len(imagenes)}

    hilos = []
    for img in imagenes:
        t = threading.Thread(target=procesar_imagen_hilo, args=(img, resultados, lock, progreso))
        hilos.append(t); t.start()

    for t in hilos: t.join()
    print()

    tiempo_total = time.time() - inicio

    print("\nRESUMEN FINAL:")
    print(f"Imágenes procesadas: {len(resultados)}")
    print(f"Tiempo total: {tiempo_total:.2f} s")
    print(f"Tiempo secuencial estimado: {sum(len(i) for i in imagenes)*0.2:.2f} s")
    for k in imagenes:
        print(f"  {k}: {resultados[k]} KB")

if __name__ == "__main__":
    hilos_version()
