from borracho_camina.borracho import BorrachoTradicional
from borracho_camina.campo import Campo
from borracho_camina.coordenada import Coordenada

def simular_caminata(pasos, num_intentos, tipo_de_borracho):
    distancias = []
    for _ in range(num_intentos):
        campo = Campo()
        borracho = tipo_de_borracho()
        origen = Coordenada(0, 0)
        campo.añadir_borracho(borracho, origen)
        simulacion_distancia = caminata(campo, borracho, pasos)
        distancias.append(round(simulacion_distancia, 1))
    return distancias

def caminata(campo, borracho, pasos):
    inicio = campo.obtener_coordenada(borracho)
    for _ in range(pasos):
        campo.mover_borracho(borracho)
    return inicio.distancia(campo.obtener_coordenada(borracho))

def main(distancias_de_caminata, num_intentos, tipo_de_borracho):
    for dist in distancias_de_caminata:
        # Simula la caminata para cada distancia y número de intentos
        distancias = simular_caminata(dist, num_intentos, tipo_de_borracho)
        # Genera estadísticas de las simulaciones
        distancia_media = round(sum(distancias) / len(distancias), 3)
        distancia_maxima = max(distancias)
        distancia_minima = min(distancias)
        # Imprime resultados
        print(f'{tipo_de_borracho.__name__} tuvo una caminata aleatoria de {dist} pasos')
        print(f'Distancia media: {distancia_media}')
        print(f'Distancia máxima: {distancia_maxima}')
        print(f'Distancia mínima: {distancia_minima}\n')

if __name__ == '__main__':
    distancias_de_caminata = [10, 100, 1000, 10000]
    num_intentos = 100

    main(distancias_de_caminata, num_intentos, BorrachoTradicional)