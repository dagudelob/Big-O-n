from borracho import BorrachoTradicional
from campo import Campo
from coordenada import Coordenada
import matplotlib.pyplot as plt

def graph3D(caminatas):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    
    for i, caminata in enumerate(caminatas):
        x = [punto.x for punto in caminata]
        y = [punto.y for punto in caminata]
        z = [punto.z for punto in caminata]
        ax.plot(x, y, z, label=f'Caminata {i+1}')

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title('Caminata Aleatoria 3D')
    ax.legend()
    plt.show()

def simular_caminata(pasos, num_intentos, tipo_de_borracho):
    caminatas = []
    for _ in range(num_intentos):
        campo = Campo()
        borracho = tipo_de_borracho()
        origen = Coordenada(0, 0, 0)
        campo.añadir_borracho(borracho, origen)
        
        puntos_caminata = [origen]
        for _ in range(pasos):
            campo.mover_borracho(borracho)
            puntos_caminata.append(campo.obtener_coordenada(borracho))
        
        caminatas.append(puntos_caminata)
        
    return caminatas

def main(distancias_de_caminata, num_intentos, tipo_de_borracho):
    for dist in distancias_de_caminata:
        caminatas = simular_caminata(dist, num_intentos, tipo_de_borracho)
        
        distancias = [[punto.distancia(Coordenada(0,0,0)) for punto in caminata] for caminata in caminatas]
        distancia_media = round(sum(distancias[-1]) / len(distancias[-1]), 3)
        distancia_maxima = max(distancias[-1])
        distancia_minima = min(distancias[-1])

        print(f'{tipo_de_borracho.__name__} tuvo una caminata aleatoria de {dist} pasos')
        print(f'Distancia media: {distancia_media}')
        print(f'Distancia máxima: {distancia_maxima}')
        print(f'Distancia mínima: {distancia_minima}\n')
        
        graph3D(caminatas)

if __name__ == '__main__':
    distancias_de_caminata = [10, 100, 1000, 10000]
    num_intentos = 1

    main(distancias_de_caminata, num_intentos, BorrachoTradicional)