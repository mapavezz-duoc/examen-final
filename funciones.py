import data as dt

def mostrar_menu():
    print("====== MENÚ PRINCIPAL ======")
    print("1. Unidades por tipo de arreglo")
    print("2. Búsqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arreglo")
    print("6. Salir")
    print("============================")

def obtener_opcion():
    try:
        opcion = int(input("Ingresa una opción del menú: "))
        
        if (1 <= opcion <= 6):
            return opcion
        else:
            print("Debe seleccionar una opción válida")
    except ValueError:
        print("Debes seleccionar una opción válida")

def unidades_tipo(tipo):
    total = 0

    for id in dt.arreglos:
        if dt.arreglos[id][1].strip().lower() == tipo.strip().lower():
            total += dt.bodega[id][1]

    print(f"El total de stock disponible es: {total}")

def busqueda_precio(p_min, p_max):
    encontrados = []

    for id in dt.bodega:
        precio = dt.bodega[id][0]
        stock = dt.bodega[id][1]

        if p_min <= precio <= p_max and stock is not 0:
            titulo = dt.arreglos[id][0]
            encontrados.append(titulo + "--" + id)
    
    encontrados.sort()
    if len(encontrados) == 0:
        print("No hay arreglos en ese rango de precios.")
    else:
        print(f"Los arreglos encontrados son: {encontrados}")

def actualizar_precio(codigo, nuevo_precio):
    
    for id in dt.bodega:
        if id.strip().lower() == codigo.strip().lower():
            dt.bodega[id][0] = nuevo_precio
            return True
    
    return False

def agregar_arreglo(codigo, nombre, tipo, color_principal, tamaño, incluye_tarjeta, temporada, precio, unidades):
    for id in dt.arreglos:
        if id.strip().lower() == codigo.strip().lower():
            return False
        
    dt.arreglos[codigo] = [nombre, tipo, color_principal, tamaño, incluye_tarjeta, temporada]
    dt.bodega[codigo] = [precio, unidades]
    return True

def validar_codigo(codigo):
    if codigo.strip() == "":
        return False

    for id in dt.arreglos:
        if id.strips().lower() == codigo.strip().lower():
            return False
    
    return True

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_tipo(tipo):
    return tipo.strip() != ""

def validar_color_principal(color_principal):
    return color_principal.strip() != ""

def validar_tamaño(tamaño):
    return tamaño in ('S', 'M', 'L')

def validar_incluye_tarjeta(incluye_tarjeta):
    return incluye_tarjeta in ('s', 'n')

def validar_temporada(temporada):
    return temporada.strip() != ""

def validar_precio(precio):
    try:
        p = int(precio)
    except ValueError:
        return False
    
    return p > 0

def validar_unidades(unidades):
    try:
        u = int(unidades)
    except ValueError:
        return False
    
    return u >= 0

def eliminar_arreglo(codigo):
    for id in dt.bodega:
        if id.strip().lower() == codigo.strip().lower():
            del dt.arreglos[id]
            del dt.bodega[id]
            return True
    
    return False