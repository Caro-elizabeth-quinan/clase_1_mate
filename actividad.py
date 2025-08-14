def D(t):
    return 100*t
print(f"los primeros 45 segundos se transmiten {D(45)}  megabytes.")

segundos=1.5
print(f"a los 1,5 segundos,se transmiten {D(segundos)} megabytes")
print(f"a los 1,5 minutos, se transmiten {D(90)}megabytes")

hora=1*60*60
print(f" a la hora se transmiten {D(hora)} megabytes")

def tabla():
    for i in range(0,1100,100):
        print(f"{i} segundos: {D(i)} megabytes")
tabla()
