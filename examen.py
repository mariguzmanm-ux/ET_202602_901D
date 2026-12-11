herramientas = {
    'HH01': ['taladro percutor', 'electrica', 'taladro', 'bosch', 'alemania', True],
    'HH02': ['martillo carpintero', 'manual', 'martillo', 'stanley', 'USA', True],
    'HH03': ['Sierra circular', 'electrica', 'sierra', 'dewalt', 'USA', True],
    'HH04': ['nivel laser', 'medicion', 'nivel', 'leica', 'suiza', True],
    'HH05': ['Juego llaves', 'manual', 'llave', 'tramontina', 'Brazil', False],
    'HH06': ['lijadora orbital', 'electrica', 'lijadora', 'makita', 'japon', True],
}

bodega = {
    'HH01': [89990, 8],
    'HH02': [12990, 12],
    'HH03': [149990, 3],
    'HH04': [199990, 0],
    'HH05': [34990, 6],
    'HH06': [79990, 4],
}


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
        except ValueError:
            pass
        print("Debe seleccionar una opción válida")


def validar_texto(texto):
    return texto.strip() != ""


def validar_sn(valor):
    return valor == "s" or valor == "n"


def validar_tipo(valor, permitidos):
    for tipo in permitidos:
        if valor == tipo:
            return True
    return False


def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False


def total_unidades(datos, stock, categoria):
    total = 0
    for codigo in datos:
        if datos[codigo][1].lower() == categoria.lower():
            total += stock[codigo][1]
    print("El total de unidades disponibles es:", total)


def buscar_precio(datos, stock, minimo, maximo):
    resultados = []
    for codigo in stock:
        if minimo <= stock[codigo][0] <= maximo and stock[codigo][1] > 0:
            resultados.append(datos[codigo][0] + "--" + codigo)
    resultados.sort()
    if len(resultados) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        print("Las herramientas encontradas son:", resultados)


def actualizar_precio(stock, codigo, precio):
    if buscar_codigo(stock, codigo):
        stock[codigo][0] = precio
        return True
    return False


def agregar_registro(datos, stock, codigo, ficha, precio, unidades):
    if buscar_codigo(datos, codigo) or buscar_codigo(stock, codigo):
        return False
    datos[codigo] = ficha
    stock[codigo] = [precio, unidades]
    return True


def eliminar_registro(datos, stock, codigo):
    if buscar_codigo(datos, codigo) and buscar_codigo(stock, codigo):
        del datos[codigo]
        del stock[codigo]
        return True
    return False


while True:
    print("1.unidades por categoria")
    print("2. busqueda de herramientas por rango de precio")
    print("3. actualizar precio de herramienta")
    print("4. agregar herramienta")
    print("5. eliminar herramienta")
    print("6. salir")
    opcion = leer_opcion()

    if opcion == 1:
        categoria = input("Ingrese categoría a consultar: ").strip()
        total_unidades(herramientas, bodega, categoria)

    elif opcion == 2:
        while True:
            try:
                minimo = int(input("Ingrese precio mínimo: "))
                maximo = int(input("Ingrese precio máximo: "))
                if 0 <= minimo <= maximo:
                    break
                print("Rango inválido")
            except ValueError:
                print("Debe ingresar valores enteros")
        buscar_precio(herramientas, bodega, minimo, maximo)

    elif opcion == 3:
        seguir = "s"
        while seguir == "s":
            codigo = input("Ingrese código de la herramienta: ").strip().upper()
            try:
                precio = int(input("Ingrese nuevo precio: "))
                if precio <= 0:
                    print("Precio inválido")
                elif actualizar_precio(bodega, codigo, precio):
                    print("Precio actualizado")
                else:
                    print("La herramienta no existe")
            except ValueError:
                print("Debe ingresar un entero")
            seguir = input("¿Actualizar otro (s/n)?: ").strip().lower()
            while not validar_sn(seguir):
                seguir = input("Ingrese s o n: ").strip().lower()

    elif opcion == 4:
        codigo = input("Código: ").strip().upper()
        if not validar_texto(codigo) or buscar_codigo(bodega, codigo):
            print("Código inválido o duplicado")
            continue
        nombre = input("Nombre: ").strip()
        if not validar_texto(nombre):
            print("Dato inválido: nombre")
            continue
        categoria = input("Categoría (electrica/manual/medicion): ").strip().lower()
        if not validar_tipo(categoria, ["electrica", "manual", "medicion"]):
            print("Dato inválido: categoria")
            continue
        tipo_herr = input("Tipo de herramienta: ").strip()
        if not validar_texto(tipo_herr):
            print("Dato inválido: tipo")
            continue
        marca = input("Marca: ").strip()
        if not validar_texto(marca):
            print("Dato inválido: marca")
            continue
        pais = input("País de origen: ").strip()
        if not validar_texto(pais):
            print("Dato inválido: país")
            continue
        flag = input("¿Certificada/Disponible? (s/n): ").strip().lower()
        if not validar_sn(flag):
            print("Dato inválido: flag")
            continue
        try:
            precio = int(input("Precio: "))
            unidades = int(input("Unidades: "))
        except ValueError:
            print("Debe ingresar valores enteros")
            continue
        if precio <= 0 or unidades < 0:
            print("Precio o unidades inválidos")
            continue
        ficha = [nombre, categoria, tipo_herr, marca, pais, flag == "s"]
        if agregar_registro(herramientas, bodega, codigo, ficha, precio, unidades):
            print("Registro agregado")
        else:
            print("Código duplicado")

    elif opcion == 5:
        codigo = input("Código: ").strip().upper()
        if eliminar_registro(herramientas, bodega, codigo):
            print("Registro eliminado")
        else:
            print("El código no existe")

    else:
        print("Programa finalizado.")
        break
