
def a_cero(exam = None):
    if exam == None:
        exam = 0
    return exam 
    
#por facilidad a la hora de cambiar las variables de valor automaticamente
#  se crea una funcion que ponga a cero la variable que tenga como parametro

def nota_teoria(exam1: None, exam2: None):
    
    exam1 = a_cero(exam1)
    exam2 = a_cero(exam2)

    nota_final = (exam1+exam2)/2
    return nota_final  #se debe devolver el resultado de la funcion, no hacer un print

def nota_cuatrimestre(exam1,exam2,exPractica):
    exam1 = a_cero(exam1)
    exam2 = a_cero(exam2)
    exPractica = a_cero(exPractica)
    notafinal = exam1 * 0.15 + exam2 * 0.15 + 0.7 * exPractica
    if nota_teoria(exam1,exam2) < 4:
        notafinal = 0
    return notafinal

def nota_continua(teoricos, practicos):
    cuatri1 = nota_cuatrimestre(teoricos[0],teoricos[1],practicos[0])
    cuatri2 = nota_cuatrimestre(teoricos[2],teoricos[3],practicos[1])
    media = nota_teoria(cuatri1,cuatri2)
    if cuatri1 >= 5 and cuatri2 >= 5:
        nota = media
    else:
        nota = min(4,media)
    return nota
