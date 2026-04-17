import json

# PUNTO 1: Abrir el archivo y cargar los datos en json_file
with open('myfile.json', 'r') as file:
    json_file = json.load(file)

# PUNTO 2: Cargar el contenido en un string llamado ourjson
# (json.dumps convierte los datos en un string de texto)
ourjson = json.dumps(json_file)

# PUNTO 3: Imprimir usando los datos cargados
print("El token de acceso es: {}".format(json_file['access_token']))
print("El token caduca en {} segundos.".format(json_file['expires_in']))