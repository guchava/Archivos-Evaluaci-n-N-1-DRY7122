# Script para solicitar y mostrar información del alumno

def solicitar_informacion():
    print("--- Registro de Información de Evaluación ---\n")
    
    # Solicitud de datos al usuario
    nombre = input("Ingrese su nombre: ")
    apellido = input("Ingrese su apellido: ")
    codigo_seccion = input("Ingrese su Código-sección: ")
    sede = input("Ingrese su sede: ")
    
    # Mostrar la información en pantalla
    print("\n-------------------------------------------")
    print("Información Registrada:")
    print(f"Alumno: {nombre} {apellido}")
    print(f"Sección: {codigo_seccion}")
    print(f"Sede: {sede}")
    print("-------------------------------------------")

if __name__ == "__main__":
    solicitar_informacion()