#Crear una lista de 200 notas

#En Python debo usar librerias para facilitar mi trabajo

import random
numeroAleatorio = random.randint(1,5)

print(f"El numero generado es: {numeroAleatorio}")
notas = []
for i in range(5):
    
    nota=random.randint(1,5)
    #como agregar un elemento a una lista
    notas.append(nota)


#Probando los metodos de las listas (list methods)
#notas.insert(0,45)
 #inserta un elemento en la posicion indicada
#notas.remove(3) #elimina la primera ocurrencia del elemento indicado                                                    
#notas.pop(0) #elimina el elemento en la posicion indicada
#notas.sort() #ordena la lista de menor a mayor
#notas.sort(reverse=True) #ordena la lista de mayor a menor
#valor=notas.index(45) #devuelve la posicion del primer elemento encontrado
notas.clear() #elimina todos los elementos de la lista
print(valor)