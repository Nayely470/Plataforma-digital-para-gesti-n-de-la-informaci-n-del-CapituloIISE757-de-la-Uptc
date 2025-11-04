from flask import Flask,jsonify,request 
from Asistentes import AsistentesEvento
from flask_cors import CORS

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