#------------------Puede elegir los ejercicios que desea ver-----------------
while True: 
    print("\n" + "="*30)
    print("   SELECCIÓN DE EJERCICIOS")
    print("="*30)
    print("1) Caja del Kiosco")
    print("2) Acceso al Campus y Menú Seguro")
    print("3) Agenda de Turnos con Nombres (sin listas)")
    print("4) Escape Room: La Bóveda")
    print("5) Escape Room: La Arena del Gladiador")
    print("0) Salir del programa")
    seleccion = input("\n¿Qué ejercicio deseas ejecutar? (0-5): ").strip()

#Ejercicio 1) “Caja del Kiosco”
    if seleccion == "1":
        print("\n--- EJECUTANDO EJERCICIO 1 ---")

        # 1. Nombre del cliente.

        while True:
            nombre = input("Ingrese el nombre del cliente: ").strip()
            if nombre == "":
                print("ERROR: El campo no puede estar vacío, porfavor inténtelo nuevamente.")
            elif nombre.isalpha():
                break
            else:
                print("ERROR: El nombre solo debe tener letras, porfavor inténtelo nuevamente.")

# 2. Cantidad de productos.

        while True:
            cant_str = input("ingrese la cantidad de productos que desea comprar: ").strip()
            if cant_str.isdigit():
                cantidad = int(cant_str)
                if cantidad > 0:
                    break
                else:
                    print("ERROR: la cantidad no puede ser 0, porfavor inténtelo nuevamente.")
            else: 
                print("ERROR: el número debe ser positivo y entero, porfavor inténtelo nuevamente.")

        total_sin_descuento = 0
        total_con_descuento = 0

#3. Procesando productos.

        for i in range(1,cantidad + 1):
    #Precio del producto.
            while True:
                precio_str = input(f"ingrese el precio del producto {i}: $").strip()
                if precio_str.isdigit():
                   precio = int(precio_str)
                   break
                else:
                    print("ERROR : El precio debe ser un número entero y positivo, inténtelo nuevamente.")
    
    #Aplicamos el descuento al producto.

            while True:
                descuento_str = input("El producto tiene descuento? (S/N) ").strip().lower()
                if descuento_str in ["s", "n"]:
                    break
                else:
                    print("ERROR: Porfavor ingrese solo 's' (con descuento) o 'n' (sin descuento).")
    
    #Calculamos el descuento del producto.

            if descuento_str == "s":
                precio_final = precio * 0.9
            else:
                precio_final = precio 

            total_sin_descuento += precio
            total_con_descuento += precio_final

        #Resultado final.
        ahorro = total_sin_descuento - total_con_descuento
        promedio = total_con_descuento / cantidad

# ------------------Salida------------------

        print("\nCliente:", nombre)
        print("cantidad de productos:", cantidad)
        print(f"\nTotal sin descuentos: $ {total_sin_descuento}")
        print(f"Total con descuentos: $ {total_con_descuento:.2f}")
        print(f"Ahorro: $ {ahorro:.2f}")
        print(f"Promedio por producto: $ {promedio:.2f}")

        #Seguir adelante o cambiar a otro ejercicio.

        while True:
            print("\n" + "-"*30)
            final = input("¿Desea elegir otro ejercicio? (S/N): ").strip().lower()
            if final == "s":
                break 
            elif final == "n":
                print("¡Gracias por usar el sistema!")
                seleccion = "0"
                break
            else:
                print("ERROR: Porfavor ingrese solo 'n'(si no quiere seguir con los ejercicios y salir del sistema) o 's' (si quiere seguir con otro ejercicio)")
        if seleccion == "0": break

#Ejercicio 2) “Acceso al Campus y Menú Seguro”

    elif seleccion == "2":
        print("\n--- EJECUTANDO EJERCICIO 2 ---")
#Credenciales validas
        USUARIO_CORRECTO = "alumno"
        CLAVE_CORRECTA = "python123"

        intentos = 0
        acceso_concedido = False

        print("----------Acceso al campus----------\n")

#Número de intentos.

        while intentos < 3 and not acceso_concedido:
            intentos += 1

            print(f"Intento {intentos}/3 - Usuario: ", end="")
            Usuario = input().strip()

            print("Clave: ", end="")
            Clave = input().strip()

#Verificacion
            if Usuario == "" or Clave == "":
                print ("ERROR: Usuario y Clave no puede estar vacías.\n")
                continue

#Validacion de credenciales.
            if Usuario == USUARIO_CORRECTO and Clave == CLAVE_CORRECTA:
                acceso_concedido = True
                print("Acceso concedido.\n")
            else:
                print("ERROR: Credenciales inválidas.\n")

#Se bloquea la cuenta.

        if not acceso_concedido:
            print("Cuenta bloqueada")
        else:

#Menu principal
            while True:
                print("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
                opcion=input("Opción: ").strip()

                if not opcion.isdigit():
                    print("ERROR: Ingrese un número válido e inténtelo de nuevo.")
                    continue
                opcion= int(opcion)

                if opcion < 1 or opcion > 4:
                    print("ERROR: opción fuera de rango.")
                    continue

                if opcion == 1:
                    print("Inscripto\n")
        
                elif opcion == 2:
                    print("\n------Cambiar Clave------")
                    while True:
                        print("Nueva clave: ", end="")
                        nueva_clave = input().strip()

                        if len(nueva_clave) < 6:
                            print("ERROR: mínimo 6 caracteres.")
                            continue
                        print("Confrimar nueva clave: ", end="")
                        confirmar = input().strip()


                        if nueva_clave == confirmar:
                            print(f"Nueva clave: {nueva_clave}")
                            print("Clave cambiada exitosamente.\n")
                            break
                        else:
                            print("ERROR: las claves no coinciden, inténtelo nuevamente.\n")

                elif opcion == 3:
                    print ("La mejor manera de predecir el futuro es crearlo")

                elif opcion == 4:
                    print("!Adios!")
                    break

                #Seguir adelante o cambiar a otro ejercicio.

        while True:
            print("\n" + "-"*30)
            final = input("¿Desea elegir otro ejercicio? (S/N): ").strip().lower()
            if final == "s":
                break 
            elif final == "n":
                print("¡Gracias por usar el sistema!")
                seleccion = "0"
                break
            else:
                print("ERROR: Porfavor ingrese solo 'n'(si no quiere seguir con los ejercicios y salir del sistema) o 's' (si quiere seguir con otro ejercicio)")
        if seleccion == "0": break

#Ejercicio 3) (Alta) — “Agenda de Turnos con Nombres (sin listas)”

    elif seleccion == "3":
            print("\n--- EJECUTANDO EJERCICIO 3 ---")

#Turnos

            lunes1= "" 
            lunes2= ""
            lunes3= ""
            lunes4= ""

            martes1= ""
            martes2= ""
            martes3= ""

        #Nombre del operador.

            while True:
                operador = input("Porfavor ingrese el nombre del operador: ").strip()
                if operador == "":
                    print("ERROR: El camoi no puede estar vacío, porfavor inténtelo nuevamente.")
                elif operador.isalpha():
                    print(f"Bienvenido/a, {operador}\n")
                    break
                else:
                    print("ERROR: El nombre solo debe contener letras, porfavor inténtelo nuevamente.")

        #Menu principal

            while True:
                print("\n" + "-"*40)
                print("1) Reservar turno")
                print("2) Cancelar turno")
                print("3) Ver agenda del día")
                print("4) Ver Resumen general")
                print("5) Cerrar sistema")
                print("-"*40)

                opcion = input("Opción: ").strip()

                if not opcion.isdigit():
                    print("ERROR: Ingrese un número válido.")
                    continue

                opcion = int(opcion)
                
                if opcion < 1 or opcion > 5:
                    print("ERROR: Opcion fuera de rango, porfavor inténtelo nuevamente.")
                    continue

        #Reservar turno. 

                if opcion == 1:
                    while True:
                        dia = input("\nElija el día que quiera reservar (1 = Lunes, 2 = Martes) ").strip()
                        if dia == "1" or dia == "2":
                            break
                        else:
                            print("ERROR: ingrese 1 o 2 e inténtelo nuevamente.")

                    while True:
                        paciente = input("Nombre del paciente: "). strip()
                        if paciente == "":
                            print("ERROR: El campo no puede estar vacío.")
                        elif paciente.isalpha():
                            break
                        else:
                            print("Error: El nombre del paciente solo debe contener letras, porfavor inténtelo nuevamente.")

        #Reservas

                    reservado = False

                    if dia == "1":
                        #Verificacion.
                        
                        if paciente == lunes1:
                            print("ERROR: El paciente ya tiene turno en el Turno 1.")
                        elif paciente == lunes2:
                            print("ERROR: El paciente ya tiene turno en el Turno 2.")
                        elif paciente == lunes3: 
                            print("ERROR: El paciente ya tiene turno en el Turno 3.")
                        elif paciente == lunes4:
                            print("ERROR: El paciente ya tiene turno en el Turno 4.")
                
                        #Reservando al paciente día lunes.

                        elif lunes1 == "":
                            lunes1 = paciente 
                            reservado = True
                        elif lunes2 == "":
                            lunes2 = paciente
                            reservado = True
                        elif lunes3 == "":
                            lunes3 = paciente
                            reservado = True
                        elif lunes4 == "":
                            lunes4 = paciente
                            reservado = True
                    else:
                        #Verificacion

                        if paciente == martes1:
                            print("ERROR: El paciente ya tiene turno en el Turno 1.")
                        elif paciente == martes2:
                            print("ERROR: El paciente ya tiene turno en el Turno 2.")
                        elif paciente == martes3:
                            print("ERROR: El paciente ya tiene turno en el Turno 3.")
                    
                        #Reservando al paciente día martes.

                        elif martes1 == "":
                            martes1 = paciente
                            reservado = True
                        elif martes2 == "":
                            martes2 = paciente 
                            reservado = True
                        elif martes3 == "":
                            martes3 = paciente
                            reservado = True

                    if reservado:
                        print("Turno reservado.")
                    else:
                        if dia == "1" and lunes4 != "":
                            print("No hay turnos disponibles")
                        elif dia == "2" and martes3 != "":
                            print("No hay turnos disponibles")
        #Cancelar Turno.

                elif opcion == 2:
                    while True:
                        dia = input("\nElija el dia que quiera cancelar (1 = Lunes, 2 = Martes) ").strip()
                        if dia in ["1", "2"]:
                            break
                        print("ERROR: Ingrese 1 o 2 e inténtelo nuevamente.")

                    paciente = input("El nombre del paciente que quiere cancelar es: ").strip()

                    cancelado = False

                    if dia == "1":
                        if lunes1 == paciente: lunes1 = ""; cancelado = True
                        elif lunes2 == paciente: lunes2 = ""; cancelado = True
                        elif lunes3 == paciente: lunes3 = ""; cancelado = True
                        elif lunes4 == paciente: lunes4 = ""; cancelado = True
                    else:
                        if martes1 == paciente: martes1 = ""; cancelado = True
                        elif martes2 == paciente: martes2 = ""; cancelado = True
                        elif martes3 == paciente: martes3 = ""; cancelado = True

                    if cancelado:
                        print("Turno cancelado.")
                    else:
                        print("No se encontro ese paciente.")

        #Agenda del día.
                elif opcion == 3:
                    while True:
                        dia = input("\nVer agenda del dia (1 = Lunes, 2 = Martes):").strip()
                        if dia in ["1", "2"]:
                            break
                        print("Error: ingrese 1 o 2 e inténtelo nuevamente.")

                    print(f"\n--- Agenda del {'Lunes'if dia=='1' else 'Martes'}---")
                    
                    if dia == "1":
                        print(f"Turno 1: {'(libre)' if lunes1 == '' else lunes1}")
                        print(f"Turno 2: {'(libre)' if lunes2 == '' else lunes2}")
                        print(f"Turno 3: {'(libre)' if lunes3 == '' else lunes3}")
                        print(f"Turno 4: {'(libre)' if lunes4 == '' else lunes4}")
                    else:
                        print(f"Turno 1: {'(libre)' if martes1 == '' else martes1}")
                        print(f"Turno 2: {'(libre)' if martes2 == '' else martes2}")
                        print(f"Turno 3: {'(libre)' if martes3 == '' else martes3}")

        #Resumen general.
                elif opcion == 4:

                #Ocupados lunes
            
                    ocup_lunes = 0
                    if lunes1 != "": ocup_lunes += 1
                    if lunes2 != "": ocup_lunes += 1
                    if lunes3 != "": ocup_lunes += 1
                    if lunes4 != "": ocup_lunes += 1

                #Ocupados martes

                    ocup_martes = 0
                    if martes1 != "": ocup_martes += 1
                    if martes2 != "": ocup_martes += 1
                    if martes3 != "": ocup_martes += 1

                #Disponibles

                    disp_lunes = 4 - ocup_lunes
                    disp_martes = 3 - ocup_martes

                    print("\n--- Resumen general ---")
                    print(f"Lunes --> Ocupados: {ocup_lunes} | Disponibles: {disp_lunes}")
                    print(f"Martes --> Ocupados: {ocup_martes} | Disponibles: {disp_martes}")

                    if ocup_lunes > ocup_martes:
                        print("El día con más turnos ocupados es: Lunes")
                    elif ocup_martes > ocup_lunes:
                        print("El Día con más turnos ocupados es: Martes")
                    else:
                        print("Hay un empate: ambos dias tienen la misma cantidad de turnos ocupados.")

        #Salir

                elif opcion == 5:
                    print(f"\n¡Hasta luego, {operador}!")
                    break

                #Seguir adelante o cambiar a otro ejercicio.

            while True:
                print("\n" + "-"*30)
                final = input("¿Desea elegir otro ejercicio? (S/N): ").strip().lower()
                if final == "s":
                    break 
                elif final == "n":
                    print("¡Gracias por usar el sistema!")
                    seleccion = "0"
                    break
                else:
                    print("ERROR: Porfavor ingrese solo 'n'(si no quiere seguir con los ejercicios y salir del sistema) o 's' (si quiere seguir con otro ejercicio)")
            if seleccion == "0": break

#Ejercicio 4 — “Escape Room: La Bóveda”

    elif seleccion == "4":
        print("\n--- EJECUTANDO EJERCICIO 4 ---")  

        #Variables

        energia = 100
        tiempo = 12
        cerraduras_abiertas = 0
        alarma = False
        codigo_parcial = ""

        #Regla anti-spam.

        forzar_repetidamente = 0

#Nombre del agente.

        while True:
            nombre = input("ID de Agente requerido, porfavor escriba su nombre. ")
            if nombre == "":
                print("ERROR: El campo no puede estar vacío.")
            elif nombre.isalpha():
                print(f"\nBienvendi Agente {nombre}.Inicia la mision...\n")
                break
            else:
                print("ERROR: El nombre solo permite letras.")
#Mision de la Boveda.
        print("Mision Iniciada. Tienes que abrir 3 cerraduras antes de que se acabe tu energía o tiempo.\n")

        while cerraduras_abiertas < 3 and energia > 0 and tiempo > 0:
            if alarma == True and tiempo <= 3:
                print("\n!La boveda se cerró por la alarma  y por el poco tiempo que queda")
                break   

            print(f"\n{'-'*30}")
            print(f"Energía: {energia}% | Tiempo: {tiempo} min | Cerraduas: {cerraduras_abiertas}/3")
            print(f"{'-'*30}")
            print("1) Forzar cerradura (-20 energía, -2 tiempo)")
            print("2) Hackear panel (-10 energía, -3 tiempo)")
            print("3) Descanzar (+15 energía, -1 tiempo)")
            print("4) Salir de la misión")
            print(f"{'-'*35}")

            opcion = input("Elige una opción: ").strip()
            
            if not opcion.isdigit():
                print("ERROR: Ingresa un número válido.")
                continue

            opcion = int(opcion)

            if opcion < 1 or opcion > 4:
                print("ERROR: Opción fuera de rango.")
                continue

#Forzar cerradura:
            
            if opcion == 1:
                forzar_repetidamente += 1
                energia -= 20
                tiempo -= 2
            
                if energia <= 0 or tiempo <= 0: break

                print("\n Forzando la cerradura...")

        #Regla anti-spam 3 veces seguidas.

                if forzar_repetidamente >= 3:
                    print("La cerradura se trabó, activación de alarma.")
                    alarma = True

        #Riesgo de alarma.

                elif energia <40:
                    print("¡Estas muy débil! Riesgo alto de activar alarma...")     
                    while True:
                        riesgo = input("Elige un número (1-3): ").strip()
                        if riesgo.isdigit() and riesgo in ["1", "2", "3"]:
                            break
                        print("ERROR: Solo ingrese los numeros 1, 2 o 3.")
                    if int(riesgo) == 3:
                        print("¡Activaste la alarma!")
                        alarma = True
                    else:
                        print("Pese a la peligrosidad, la apertura de la cerradura fue exitosa.")
                        cerraduras_abiertas += 1
            
                else:
                    print("¡Cerradura abierta!")
                    cerraduras_abiertas += 1                  
        
#Hackear alarma.

            elif opcion == 2:
                forzar_repetidamente = 0
                energia -= 10
                tiempo -= 3

                if energia <= 0 or tiempo <= 0:
                    break

                print("\n Iniciando hackeo del panel...")

                for i in range(4):
                    letra= input(f"Paso {i+1}/4 - Inrese una letra: ").strip().lower()
                    if letra.isalpha() and len(letra) == 1:
                        codigo_parcial+="A"
                        print(f"Codigo parcial:{ codigo_parcial}")
                    else:
                        print("Letra invalida, se pierde el progreso, Consejo: solo escriba una letra.")

                #Probando apertura de la cerradura.

                if len(codigo_parcial) >= 8 and cerraduras_abiertas <3:
                    print("¡Sistema Hackeado! Se abrió la cerradura.")
                    cerraduras_abiertas +=1
                    codigo_parcial = "" 

#Descanzar.

            elif opcion == 3:
                forzar_repetidamente = 0
                recuperacion = 15

                if alarma: 
                    recuperacion = 5
                    print("La alarma sigue activa... perdiste 10 de energía extra.")

                energia += recuperacion

                if energia > 100:
                    energia = 100

                tiempo -= 1    
                print("\n Descando... Energía recuperada.")

#Salir.

            elif opcion == 4:
                print(f"\nAgente {nombre} abandonó la mision.")
                break

#------------------Fin del juego------------------

        print(f"\n{'-'*40}")

        if cerraduras_abiertas == 3:
            print(f"\n¡Felicidades Agente! {nombre} Has abierto la bóveda.")
            print("Misión Exitosa --- Nos Vamos a Casa")
        elif alarma:
            if tiempo <= 3:
                print("Sistema Bloqueado (Alarma + Tempo Agotado) --- Misión Fallida")
            else:
                print("Alarma activada --- Misión Fallida")
        elif energia <= 0:
            print("Te quedaste sin energía --- Misión Fallida")
        elif tiempo <= 0:
            print(" Se acabo el tiempo --- Mision Fallida")
        else:
            print("Mision Terminada.")

        print(f"Estadisticas finales ---> Energía: {energia}% | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
      
            #Seguir adelante o cambiar a otro ejercicio.

        while True:
            print("\n" + "-"*30)
            final = input("¿Desea elegir otro ejercicio? (S/N): ").strip().lower()
            if final == "s":
                break 
            elif final == "n":
                print("¡Gracias por usar el sistema!")
                seleccion = "0"
                break
            else:
                print("ERROR: Porfavor ingrese solo 'n'(si no quiere seguir con los ejercicios y salir del sistema) o 's' (si quiere seguir con otro ejercicio)")
        if seleccion == "0": break

#Ejercicio 5 — “Escape Room:"La Arena del Gladiador".

    elif seleccion == "5":
        print("\n--- EJECUTANDO EJERCICIO 5 ---")

#Variables.
        vida_jugador = 100
        vida_enemigo = 100
        pociones = 3
        daño_jugador= 15
        daño_enemigo= 12
        turno_jugador = True

#Nombre del gladiador.

        while True:
            nombre = input("Nombre del Gladiador: ").strip()
            if nombre == "":
                print("ERROR: Solo se permiten letras, porfavor inténtelo de nuevo.")
            elif nombre.isalpha():
                break
            else:
                print("ERROR: solo se permiten letras, porfavor inténtelo de nuevo.")

        print("\n--- Iniciio del Combate ---")
        print(f"{nombre} (HP:{vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

#Ciclo del combate.
        #Turno del jugador.

        while vida_jugador > 0 and vida_enemigo > 0:
            
            if turno_jugador:
                print(f"\n--- Turno de {nombre} ---")
                print(f"{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
                print("1) Ataque pesado")
                print("2) Ráfaga Veloz")
                print("3) Curar")

                while True:
                    opcion = input("\nElige acción: ").strip()
                    if not opcion.isdigit():
                        print("ERROR: Ingrese un número válido.")
                    else:
                        opcion = int(opcion)
                        if 1 <= opcion <= 3:
                            break
                        else:
                            print("ERROR: Opción fuera de rango (1-3).")

        #Acciones.

                if opcion == 1: 
                    if vida_enemigo < 20:
                        daño_final = float(daño_jugador * 1.5)
                        print("¡GOLPE CRÍTICO!")
                    else:
                        daño_final = float(daño_jugador)

                    vida_enemigo -= daño_final
                    print(f"¡Atacaste al enemigo por {daño_final} puntos de daño!")
            
                elif opcion == 2:
                    print("--> ¡Iniciaste una ráfaga de golpes!")
                    for _ in range (3):
                        vida_enemigo -= 5
                        print("-> Golpe conectado por 5 de daño")

                elif opcion == 3:
                    if pociones > 0:
                        vida_jugador += 30
                        pociones -= 1
                        print(f"¡Te curaste +30 HP! Pociones restantes: {pociones}")
                    else:
                        print("¡No te quedan pociones!")

                if vida_jugador < 0:
                    vida_jugador = 0

        #Turno del enemigo.

            else:
                print("\n--- Turno del Enemigo---")
                vida_jugador -= daño_enemigo
                print(f"¡El enemigo te atacó por {daño_enemigo} puntos de daño!")

                if vida_jugador < 0:
                    vida_jugador = 0
                
            turno_jugador = not turno_jugador

#------------------Fin del juego------------------

        print("\n" +"-" *40)
        if vida_jugador > 0:
            print(f"¡Victoria! {nombre} ha ganado la batalla.")
        else:
            print("Derrota. Has caído en combate.")

        print(F"\nEstadísticas finales:")
        print(f"{nombre} (HP: {vida_jugador}) | Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

            #Cambiar a otro ejercicio.

        while True:
            print("\n" + "-"*30)
            final = input("¿Desea elegir otro ejercicio? (S/N): ").strip().lower()
            if final == "s":
                break 
            elif final == "n":
                print("¡Gracias por usar el sistema!")
                seleccion = "0"
                break
            else:
                print("ERROR: Porfavor ingrese solo 'n'(si no quiere seguir con los ejercicios y salir del sistema) o 's' (si quiere seguir con otro ejercicio)")
        if seleccion == "0": break
                
#Despedida 

print("\n" + "-"*30)
print("   SISTEMA FINALIZADO")
print("   Gracias por usar mi programa.")
print("   ATT: Guillermo Alejandro Crespo Camacho")
print("-"*30)