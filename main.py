from flask import Flask, request
from flask import render_template

app = Flask(__name__)

@app.route('/', methods = ["GET","POST"])
def inicio():
    return render_template("index.html")

@app.route('/ejercicioUno', methods = ["GET","POST"])
def ejercicioUno():
    if request.method == "POST":
        sw=0
        #lectura campos de texto
        nota1 = request.form["tNota1"]
        nota2 = request.form["tNota2"]
        nota3 = request.form["tNota3"]
        asistencia = request.form["tAsistencia"]



        #declaración
        pConclusion = ""
        pPromedio = 0

        if nota1 == "" or nota2 == "" or nota3 == "" or asistencia == "":
            sw=1
            pConclusion = "Los 4 datos son obligatorios"

        elif int(nota1) < 10 or int(nota1) > 70 or int(nota2) < 10 or int(nota2) > 70 or int(nota3) < 10 or int(nota3) > 70:
            sw=1
            pConclusion = "Debe ingresar Notas entre 10 y 70"
        elif int(asistencia) < 0 or int(asistencia) > 100:
            sw=1
            pConclusion = "Debe ingresar Asistencia entre 0 y 100"

        if sw == 0:
            pPromedio = (int(nota1) + int(nota2) + int(nota3)) / 3


            if pPromedio >= 40 and int(asistencia) > 75:
                pConclusion = "Aprobado"
            elif pPromedio < 40 and int(asistencia) > 75:
                pConclusion = "Reprobado: Promedio menor a 40"
            elif pPromedio >= 40 and int(asistencia) <= 75:
                pConclusion = "Reprobado: No cumple con el porcentaje de asistencia"

        return render_template("ejercicioUno.html",conclusion=pConclusion, promedio = pPromedio )

    return render_template("ejercicioUno.html")

@app.route('/ejercicioDos', methods = ["GET","POST"])
def ejercicioDos():
    if request.method == "POST":
        sw=0
        #lectura campos de texto
        nombre1 = request.form["tNombre1"].strip()
        nombre2 = request.form["tNombre2"].strip()
        nombre3 = request.form["tNombre3"].strip()

        pConclusion = ""
        pCaracteres = 0
        if nombre1 == "" or nombre2 == "" or nombre3 == "":
            sw=1
            pConclusion = "Los 3 nombres son obligatorios"
        elif len(nombre1) == len(nombre2) and len(nombre1) == len(nombre3):
            sw = 1
            pConclusion = "Los 3 nombres tienen el mismo largo"

        #si pasa las validaciones se hace la comparación
        if sw ==0:
            if len(nombre1) > len(nombre2) and  len(nombre1) > len(nombre3):
                pConclusion = "El nombre con mayor cantidad de caracteres es: " +nombre1
                pCaracteres = len(nombre1)
            elif len(nombre2) > len(nombre1) and len(nombre2) > len(nombre3):
                pConclusion = "El nombre con mayor cantidad de caracteres es: " + nombre2
                pCaracteres = len(nombre2)
            elif len(nombre3) > len(nombre1) and len(nombre3) > len(nombre2):
                pConclusion = "El nombre con mayor cantidad de caracteres es: " + nombre3
                pCaracteres = len(nombre3)

        return render_template("ejercicioDos.html", conclusion=pConclusion, caracteres=pCaracteres)


    return render_template("ejercicioDos.html")

if __name__ == '__main__':
    app.run()