import sqlite3
from datetime import datetime

conexion = sqlite3.connect("gas.db")
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS entregas_gas (
        fecha TEXT,
        usuario TEXT,
        cantidad INTEGER,
        total REAL
    )
""")
conexion.commit()

carga = 0
valor = 450
enta = 0
precioe = valor * enta
empleado = 0
empleadoa = 0

empleados = {
    2014116:"Ricardo Najera",
    2014117:"Luis Garcia",
    2014118:"Pedro Hernadez",
}

print("1. ingresar usuario")
print("2. salir")
opcionprincipal = int(input("Ingrese una opcion: "))

if opcionprincipal == 1:
    while True:
        empleadon = int(input("Ingrese el numero de empleado: "))
        if empleadon in empleados:
            empleadoa = empleados[empleadon]
            print("Bienvenido:", empleadoa)
            break
        print("Empleado no encontrado, intente de nuevo.")
elif opcionprincipal == 2:
    print("Saliendo del programa, Hasta luego!")
    conexion.close()
    exit()
else:
    print("Opcion no valida.")
    conexion.close()
    exit()

print("Configurar la salida de la planta de gas")
cargac = int(input("Ingrese la cantidad de cilindros: "))
if cargac < 0:
    print("La cantidad de cilindros no puede ser negativa.")
    conexion.close()
    exit()
carga = cargac

print("Buen viaje, que tenga un buen dia")
print("La cantidad de cilindros actual es:", carga)
print("El valor total de la carga es: $", valor * carga)

while True:
    print("1. Registrar entrega de gas")
    print("2. Consultar cilindros restantes")
    print("3. Salir")
    opcion = int(input("Ingrese una opcion: "))

    if opcion == 1:
        enta = int(input("Ingrese la cantidad de cilindros entregados: "))
        if enta < 0:
            print("La cantidad de cilindros entregados no puede ser negativa.")
        elif enta > carga:
            print("No hay suficientes cilindros para entregar esa cantidad.")
        else:
            carga -= enta
            precioe = valor * enta
            print("Entrega registrada. Cilindros restantes:", carga)
            print("El valor total de la entrega es: $", precioe)

            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute("""
                INSERT INTO entregas_gas (fecha, usuario, cantidad, total)
                VALUES (?, ?, ?, ?)
            """, (fecha, empleadoa, enta, precioe))
            conexion.commit()
            print("Entrega guardada correctamente.")

    elif opcion == 2:
        print("La cantidad de cilindros restantes es:", carga)
        print("El valor total de la carga restante es: $", valor * carga)

    elif opcion == 3:
        print("Saliendo del programa, Hasta luego!")
        break

    else:
        print("Opcion no valida.")

conexion.close()