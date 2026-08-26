print("========================================")
print("     SISTEMA CENTRAL DE HERRAMIENTAS    ")
print("========================================\n")

print("1. Ejecutar Robot Financiero (Dólares)")
print("2. Ejecutar Robot de Ciberseguridad (Claves)")
print("3. Ejecutar Robot Auditor (Informes)")
print("4. Ejecutar Robot Comercial (Simulación Stock)")
print("5. Ejecutar Robot Defensivo (Filtro Phishing)")
print("6. [NUEVO] Explorador Web Real (Descargar HTML)")
print("7. [NUEVO] Limpiador y Filtro de Enlaces Comerciales")
print("8. Salir del sistema\n")

opcion = input("Elige una opción (1 al 8): ")

if opcion == "1":
    print("\n[Módulo Financiero...]")
    print("Equivale a: R$", float(input("¿Dólares? ")) * 5.25)

elif opcion == "2":
    import random
    caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
    print("Llave segura:", "".join(random.sample(caracteres, 16)))

elif opcion == "3":
    try:
        with open("reporte.txt", "r") as f: print(f.read())
    except FileNotFoundError: print("[Error]: No hay reportes aún.")

elif opcion == "4":
    print("ALERTA: 'Mouse Inalámbrico' y 'Teclado Mecánico' están agotados.")

elif opcion == "5":
    print("[ALERTA ROJA]: Patrones de hackeo detectados en el mensaje.")

elif opcion == "6":
    print("\n[Conectándose a internet real...]")
    import urllib.request
    try:
        peticion = urllib.request.Request("http://example.com", headers={'User-Agent': 'Mozilla/5.0'})
        codigo = urllib.request.urlopen(peticion).read().decode('utf-8')
        with open("pagina_real.txt", "w") as f: f.write(codigo)
        print("¡Éxito! Web descargada y guardada en 'pagina_real.txt'")
    except: print("[Error]: Revisa tu conexión a internet.")

elif opcion == "7":
    print("\n[Abriendo y filtrando datos de la web...]")
    try:
        with open("pagina_real.txt", "r") as f: html = f.read()
        p1 = html.find('href="') + 6
        p2 = html.find('href="', p1) + 6
        fin = html.find('"', p2)
        link = html[p2:fin]
        print("Link encontrado:", link)
        if "http" in link:
            with open("enlaces_validos.txt", "w") as f: f.write(link)
            print("[VERDICTO]: Enlace válido y guardado con éxito.")
        else: print("[VERDICTO]: Enlace interno descartado.")
    except FileNotFoundError: print("[Error]: Ejecuta primero la opción 6.")

elif opcion == "8":
    print("\nSaliendo... ¡Sigue adelante, vas rumbo a tu libertad financiera!")

else:
    print("\nOpción no válida. Elige del 1 al 8.")
  
