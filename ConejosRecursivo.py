ConejosNacidos = 2
ConejosGrandes = 0
ConejosPadres = 0


def Conejos(n):
    global ConejosPadres
    global ConejosGrandes
    global ConejosNacidos
    
    TotalConejos = (ConejosNacidos+ConejosGrandes+ConejosPadres) / 2
    print(TotalConejos)
    
    ConejosPadres += ConejosGrandes
    ConejosGrandes = ConejosNacidos
    ConejosNacidos = ConejosPadres

    n-=1
    if n == 0:
        return
    Conejos(n)

Conejos(12)
