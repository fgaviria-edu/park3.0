from parqueadero import (
    mostrar_menu,
    ingreso_carro,
    ingreso_moto,
    retiro_carro,
    retiro_moto,
    listar_vehiculos
)

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            ingreso_carro()
        elif opcion == "2":
            ingreso_moto()
        elif opcion == "3":
            retiro_carro()
        elif opcion == "4":
            retiro_moto()
        elif opcion == "5":
            listar_vehiculos()
        elif opcion == "6":
            print("Saliendo del sistema.")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()
