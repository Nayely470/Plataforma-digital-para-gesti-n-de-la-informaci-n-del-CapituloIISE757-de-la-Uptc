from flask import Flask,jsonify,request 
from Asistentes import AsistentesEvento
from flask_cors import CORS
import pandas as pd
import matplotlib.pyplot as plt

def menu():
    while(True):
     print("----------------------------------------------")
     print("SISTEMA DE ANALISIS DE REGISTRO CERTIFICADOS")
     print("----------------------------------------------")
     print(".................MENU.........................")
     print("1. Mostar base de datos")
     print("2. Eliminar registros con valores faltantes")
     print("3. Eliminar registros repetidos")
     print("4. Rellenar datos faltante")
     print("5. Normalizar campos de texto")
     print("6. Validar formato de correos electronicos")
     print("7. Generar identificador unico por usuario")
     print("8. Verificar requisito de asistencias")
     print("9. Clasificación por tipo de participante")
     print("10. Viualizar reporte grafico")
     print("11. Visualiación de certificado")
     print("12. Descarga de certificado")
     print("13. Salir")
     opcion = input("Ingrese la opcion: ")
     if opcion == "1":
        print("-------------BASE DE DATOS------------------")
        #Acá deben visualizarse los datos que se tienen 
     elif opcion =="2": 
        print("Se eliminaran los registros con valores flatabntes")
        #En este apartado se debe tomar la base y eliminar todos los registristos 
        #que contengan datos en blanco 
     elif opcion =="3":
        print("Eliminando valores repetidos")
     elif opcion =="4":
        print("validando correos electronicos")
     elif opcion =="5":
        print("Saliendo del menu")
        break
     else:
        print("Elija una opcion valida")
menu()
app = Flask(__name__)
CORS(app)
listaAsistentes = []
listaAsistemtes2=[]


nuevoAsistente =AsistentesEvento (123,202112179,"Nayely Alexandra Vega Perez ","nayely.vega@uptc.edu.co","Ingenieria Industrial")
nuevoAsistente2 =AsistentesEvento (456,202110258,"Liliana Kateherin Ochoa ","liliana.ochoa@uptc.edu.co","Ingenieria Ambiental ")
nuevoAsistente3 =AsistentesEvento (789,202125863,"Yenifer Garcia Rivera ","yenifer.garcia@uptc.edu.co","Ingenieria Electronica")
nuevoAsistente4 =AsistentesEvento (102,202125856,"Diego Edagar Guerrero ","diego.guerrero@uptc.edu.co","Ingenieria Electronica")
nuevoAsistente5 =AsistentesEvento (234,202125563,"Jose Pineda Vargas ","jose.pineda@uptc.edu.co","Ingenieria sistemas")

listaAsistentes.append(nuevoAsistente)
listaAsistemtes2.append(nuevoAsistente2.to_json())
listaAsistemtes2.append(nuevoAsistente3.to_json())
listaAsistemtes2.append(nuevoAsistente4.to_json())
listaAsistemtes2.append(nuevoAsistente5.to_json())


print(listaAsistentes)

for elemento in listaAsistentes:
    print("Nombre: ",elemento.nombre, "Identificacion: ",elemento.identificacion )

listaAsistemtes2.append(nuevoAsistente.to_json())
print(listaAsistemtes2)

@app.route("/asistentes",methods=['GET'])
def obtenerEstudiantes():
    return jsonify(listaAsistemtes2)
if __name__ == '__main__':
    app.run(debug=True)