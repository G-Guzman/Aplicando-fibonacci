ConejosNacidos = 2
ConejosGrandes = 0
ConejosPadres = 0

while True:
    TotalConejos = (ConejosNacidos+ConejosGrandes+ConejosPadres) / 2
    print(TotalConejos)
    
    ConejosPadres += ConejosGrandes
    ConejosGrandes = ConejosNacidos
    ConejosNacidos = ConejosPadres
