from calificaciones import *

if __name__ == "__main__":
    print(f"9.1,7.2 --> {nota_teoria(9.1,7.2)}")

    print(f"9.1,7.2,7.9 --> {round(nota_cuatrimestre(9.1,7.2,7.9),3)}")
    teoricos = [(9.6,9.9,10.0,9.8)] 
    practicos =  [(9.7,9.5)]
    print(f"notas teoría:  9.6, 9.9, 10.0, 9.8 notas_práctico: 9.7, 9.5 ==>{nota_continua((9.6,9.9,10.0,9.8),(9.7,9.5))}")