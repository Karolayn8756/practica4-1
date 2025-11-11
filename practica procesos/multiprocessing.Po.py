# pool_version.py
import multiprocessing as mp
import time, os

def tarea_pool(nombre_imagen):
    """Función compatible con Pool (picklable)."""
    print(f"Pool -> {nombre_imagen} en PID {os.getpid()}")
    time.sleep(len(nombre_imagen)*0.2)
    return (nombre_imagen, len(nombre_imagen)*100)

def pool_version():
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]

    print("Procesamiento con multiprocessing.Pool...")
    inicio = time.time()

    resultados = {}
    total = len(imagenes)
    procesadas = 0
    ancho = 30

    with mp.Pool(processes=mp.cpu_count()) as pool:
        for nombre, tam in pool.imap_unordered(tarea_pool, imagenes):
            resultados[nombre] = tam
            procesadas += 1
            llenos = int((procesadas/total)*ancho)
            print(f"\rProgreso: [{'#'*llenos}{'.'*(ancho-llenos)}] {procesadas}/{total}", end='', flush=True)

    print()  # salto de línea
    tiempo_total = time.time() - inicio

    print("\nRESUMEN FINAL:")
    print(f"Imágenes procesadas: {len(resultados)}")
    print(f"Tiempo total: {tiempo_total:.2f} s")
    print(f"Tiempo secuencial estimado: {sum(len(i) for i in imagenes)*0.2:.2f} s")
    for k in imagenes:
        print(f"  {k}: {resultados[k]} KB")

if __name__ == "__main__":
    pool_version()
