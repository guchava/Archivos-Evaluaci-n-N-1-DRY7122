
def verificar_acl():
    print("--- Verificador de Rango de ACL IPv4 ---")
    
    entrada = input("Introduzca el número de ACL IPv4: ")
    
    try:
        acl_num = int(entrada)
        
        if (1 <= acl_num <= 99) or (1300 <= acl_num <= 1999):
            print(f"El número {acl_num} corresponde a una ACL Estándar.")
            
        elif (100 <= acl_num <= 199) or (2000 <= acl_num <= 2699):
            print(f"El número {acl_num} corresponde a una ACL Extendida.")
            
        else:
            print(f"El número {acl_num} no corresponde a una lista de acceso IPv4.")
            
    except ValueError:
        print("Error: Por favor, ingrese un número válido.")

if __name__ == "__main__":
    verificar_acl()