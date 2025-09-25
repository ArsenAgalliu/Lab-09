while True:
    print("\n--- MENU ---")
    print("1) Përshëndetje")
    print("2) Shuma e dy numrave")
    print("3) Ndihmë")
    print("0) Dalje")

    zgjedhja = input("Zgjedhja: ")

    if zgjedhja == "1":
        print("Përshëndetje! Mirë se erdhe në programin tonë.")
        continue

    elif zgjedhja == "2":
        a = float(input("Jep a: "))
        b = float(input("Jep b: "))
        print(f"Shuma: {round(a + b, 2)}")
        continue

    elif zgjedhja == "3":
        print("Zgjedh një nga opsionet: 1 për përshëndetje, 2 për të llogaritur shumën, 0 për dalje.")
        continue

    elif zgjedhja == "0":
        print("Programi u mbyll. Mirupafshim!")
        break

    else:
        print("Zgjedhje e pavlefshme. Provo përsëri.")
        continue
25