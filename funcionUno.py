#Funcion para crear una lista de diccionarios 
def crear_lista_diccionarios(id, documento,nombre,esBecado,cantidadEstudiantes):
    estudiantes=[]
    for _ in range(cantidadEstudiantes):
        estudiante={}
        estudiante["id"]=input("Ingrese el id del estudiante: ")
        estudiante["documento"]=input("Ingrese el documento del estudiante: ")
        estudiante["esBecado"]=input("¿es becado el estudiante? (si/no): ")
        estudiante["nombre"]=input("Ingrese el nombre del estudiante: ")
        estudiantes.append(estudiante)
    return estudiantes