count = 0
total = 0.0
min_vlera = None
max_vlera = None

while True:
    txt = input("Vlera: ").lower().strip()
    if txt == "stop":
        break
    try:
        vlera = float(txt)
        count += 1
        total += vlera
        if min_vlera is None or vlera < min_vlera:
            min_vlera = vlera
        if max_vlera is None or vlera > max_vlera:
            max_vlera = vlera
    except:
        print("Vlerë e pavlefshme")
        continue

print("-----------------")
if count == 0:
    print("Nuk u dhanë të dhëna.")
else:
    mesatare = round(total / count, 2)
    print(f"Count: {count}")
    print(f"Min: {round(min_vlera, 2)}")
    print(f"Max: {round(max_vlera, 2)}")
    print(f"Mesatare: {mesatare}")
