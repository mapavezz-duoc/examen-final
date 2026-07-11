import funciones as f

def main():
    while True:     
        f.mostrar_menu()
        opcion = f.obtener_opcion()
    
        if opcion == 1:
            plataforma = input("Ingrese el tipo de arreglo a consultar: ")
            f.unidades_tipo(plataforma)
    
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese un precio mínimo: "))
                    p_max = int(input("Ingrese un precio máximo: "))
                except ValueError:
                    print("Debe ingresar valores enteros")
                    continue
                
                if (p_min >= 0 and p_max >= 0 and p_min <= p_max):
                    break
                else:
                    print("Debe ingresar valores enteros")
            
            f.busqueda_precio(p_min, p_max)
    
        elif opcion == 3:
            while True:
                codigo = input("Ingrese código del arreglo: ")
    
                while True:
                    try:
                        nuevo_precio = int(input("Ingrese el precio del arreglo: "))
                        if nuevo_precio > 0:
                            break
                        else:
                            print("Debe ingresar valores enteros")
                    except ValueError:
                        print("Debe ingresar valores enteros")
                
                if f.actualizar_precio(codigo, nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                
                repetir = input("¿Desea actualizar otro precio? (s/n): ")
                while repetir.strip().lower() != "s" and repetir.strip().lower() != "n":
                    repetir = input("¿Desea actualizar otro precio? (s/n): ")
                if repetir.lower() == "n":
                    break
                
        elif opcion == 4:
            codigo = input("Ingresa el código del arreglo: ")
            nombre = input("Ingresa el nombre del arreglo: ")
            tipo = input("Ingresa el tipo de arreglo: ")
            color_principal = input("Ingresa el color principal del arreglo: ")
            tamaño = input("Ingresa el tamaño del arreglo (S/M/L): ")
            incluye_tarjeta = input("¿El arreglo incluye tarjeta? (s/n): ")
            temporada = input("Ingresa la temporada del arreglo: ")
            precio = input("Ingresa el precio del arreglo: ")
            unidades = input("Ingresa las unidades del arreglo: ")
    
            if not f.validar_codigo(codigo):
                print("El código no es válido o ya existe")
            elif not f.validar_nombre(nombre):
                print("El nombre no es válido")
            elif not f.validar_tipo(tipo):
                print("El tipo no es válido")
            elif not f.validar_color_principal(color_principal):
                print("El color principal no es válido")
            elif not f.validar_tamaño(tamaño):
                print("El tamaño no es válido")
            elif not f.validar_incluye_tarjeta(incluye_tarjeta):
                print("El valor de 'incluye tarjeta' no es válido")
            elif not f.validar_temporada(temporada):
                print("El valor de 'temporada' no es válido")
            elif not f.validar_precio(precio):
                print("El precio no es válido")
            elif not f.validar_unidades(unidades):
                print("El valor de 'unidades' no es válido")
            else:
                if incluye_tarjeta == "s":
                    incluye_tarjeta_bool = True
                else: 
                    incluye_tarjeta_bool = False
    
                precio_int = int(precio)
                unidades_int = int(unidades)
    
                if f.agregar_arreglo(codigo, nombre, tipo, color_principal, tamaño, incluye_tarjeta_bool, temporada, precio_int, unidades_int):
                    print("Arreglo agregado")
                else:
                    print("El código ya existe")
        
        elif opcion == 5:
            codigo = input("Ingrese código del juego: ")
            if f.eliminar_arreglo(codigo):
                print("Juego eliminado")
            else:
                print("El código no existe")
            
        elif opcion == 6:
            print("Programa finalizado.")
            break
        
        else:
            print("Debes seleccionar una opción válida")
                    
main()