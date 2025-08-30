lista=[]

def merge_sort(lista):

    if len(lista) > 1:
        # Dividir la lista en dos mitades
        mid = len(lista) // 2
        izquierda = lista[:mid]
        derecha = lista[mid:]
        print('---')
        print(f'\n índice medio: {mid}')
        print(f'Dividiendo: {lista} en {izquierda} y {derecha}')
        print('---')
        print(f'Antes de la llamada recursiva: {lista}')
        print('---')
      


        # Llamada recursiva a merge_sort en cada mitad
        # print(f'\n merge_sort(izquierda) : {merge_sort(izquierda)}')
        merge_sort(izquierda) 
        # print(f'\n merge_sort(derecha) : {merge_sort(derecha)}')
        merge_sort(derecha)

        # Inicializamos los índices para las dos sublistas
        i, j ,k = 0,0,0

        # Unir las listas: izquierda e derecha
        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] < derecha[j]:
                lista[k] = izquierda[i]
                i += 1
                print(f'lista: {lista}')
            else:
                lista[k] = derecha[j]
                j += 1
                print(f'lista: {lista}')
            k += 1

        # Si quedan elementos en izquierda, los agregamos
        while i < len(izquierda):
            lista[k] = izquierda[i]
            i += 1
            k += 1
            print(f'lista: {lista}')

        # Si quedan elementos en derecha, los agregamos
        while j < len(derecha):
            lista[k] = derecha[j]
            j += 1
            k += 1
            print(f'lista: {lista}')

    return lista

#prueba
lista = [9,7,6,8,5,4,3,1,2,0]
print(merge_sort(lista))