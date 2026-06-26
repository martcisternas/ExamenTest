def agregar_consola(consolas):
    while True:
        sigla = input("Ingrese la sigla de la consola, Ejemplo ('PS5','XSX','NSW'): ").upper()
        if sigla in consolas:
            print("La clave no puede existir previamente, ingrese una nueva.")
            return
        else:
            if len(sigla) < 2 or len(sigla) > 5:
                print("La clave de la consola debe ser de 2 a 5 caracteres.")
                continue
            else:
                if sigla == "":
                    print("La clave no puede esta vacía")
                else:
                    break

    while True:
        nombre = input("Ingrese nombre de la consola: ")
        if len(nombre) < 3 or len(nombre) > 40:
            print("El nombre debe tner entre 3 y 40 caracteres.")
            continue
        elif nombre == "":
            print("El nombre no puede estar vacío.")
        else:
            break
    
    while True:
        fabricante = input("Ingrese el fabricante de la consola: ")
        if len(fabricante) < 2 or len(fabricante) > 30:
            print("El nombre del fabricante debe tener entre 2 y 30 caracteres.")
            continue
        elif fabricante == "":
            print("El nombre del fabricante no puede estar vacío.")
            continue
        else:
            break

    while True:
        try:
            año = int(input("Ingrese el año de lanzamiento: "))
            if año < 1972 or año > 2025:
                print("El año debe estar entre 1972 y 2025.")
                continue
        except ValueError:
            print("Ingrese un número entero.")
            continue
        break

    while True:
        try:
            precio = float(input("Ingrese el precio de la consola: "))
            if precio <= 0:
                print("Debe ingresa un número decimal mayor que 0.")
                continue
        except ValueError:
            print("Ingrese un número decimal valido.")
            continue
        break

    while True:
        try:
            stock = int(input("Ingrese el stock de las consolas: "))
            if stock < 0:
                print("El stock no puede ser menor que 0.")
                continue
        except ValueError:
            print("Ingrese un número valido.")
            continue
        break

    consolas[sigla] = {
        "nombre" : nombre,
        "fabricante" : fabricante,
        "año" : año,
        "precio" : precio,
        "stock" : stock
    } 

    ventas[sigla] = {
        "precio" : precio,
        "stock" : stock
    }
    print("Consola agregada correctamente!")
        
def buscar_por_sigla(consolas):
    sigla = input("Ingrese la clave a buscar (Sigla): ").upper()
    if sigla in consolas:
        print("=== Consola Encontrada ===")
        print(f"Sigla      : {sigla}")
        print(f"Nombre     : {consolas[sigla]["nombre"]}")
        print(f"Fabricante : {consolas[sigla]["fabricante"]}")
        print(f"Año Lanz.  : {consolas[sigla]["año"]}")
        print(f"Precio     : {consolas[sigla]["precio"]}")
        print(f"Stock      : {consolas[sigla]["stock"]}")
    else:
        print("La sigla ingresada no existe, debe agregarla.")
        return

def eliminar_consola(consolas):
    sigla = input("Ingrerse la clave a eliminar (Sigla): ").upper()
    if sigla in consolas:
        del consolas[sigla]
    else:
        print("La sigla ingresada no existe, debe agregarla.")
        return 

def mostrar_consolas(consolas):
        if consolas == {}:
            print("No hay consolas registradas, volviendo.")
            return
        else:
            print("=============================")
            print("LISTADO COMPLETO DE CONSOLAS")
            print("=============================")
            for sigla in consolas:
                print(f"Sigla: {sigla} | {consolas[sigla]["nombre"]} | {consolas[sigla]["fabricante"]} | {consolas[sigla]["año"]} | ${consolas[sigla]["precio"]} | Stock:{consolas[sigla]["stock"]}")

            print(f"Total de consolas: {len(consolas)}")

consolas = {}
ventas = {}

while True:
    print("-----MENU PRINCIPAL-----")
    print("1. Agregar Consola")
    print("2. Buscar por sigla")
    print("3. Eliminar Consola")
    print("4. Mostrar todas las consolas")
    print("5. Salir")

    while True:
        try:
            op = int(input("Ingrese una opcion: "))
            break
        except ValueError:
            print("Ingrese un número valido entre 1 y 5.")
            continue

    if op == 1:
        print("Agregando...")
        agregar_consola(consolas)
    elif op == 2:
        print("Buscando...")
        buscar_por_sigla(consolas)
    elif op == 3:
        print("Eliminando...")
        eliminar_consola(consolas)
    elif op == 4:
        print("Mostrando...")
        mostrar_consolas(consolas)
    elif op == 5:
        print("Saliendo, gracias por usar el sistema.")
        break