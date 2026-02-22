"""
Hotel Reservation System - Interactive CLI
A command-line interface for managing hotels, customers, and reservations.
"""
from hotel import Hotel
from customer import Customer
from reservation import Reservation


def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 50)
    print(f"  {title}")
    print("=" * 50)


def print_menu(options):
    """Print menu options."""
    for i, option in enumerate(options, 1):
        print(f"  {i}. {option}")
    print()


def get_choice(max_option):
    """Get user choice with validation."""
    while True:
        try:
            choice = int(input("Seleccione una opcion: "))
            if 1 <= choice <= max_option:
                return choice
            print(f"Error: Ingrese un numero entre 1 y {max_option}")
        except ValueError:
            print("Error: Ingrese un numero valido")


def hotel_menu(hotel_manager):
    """Hotel management submenu."""
    while True:
        print_header("GESTION DE HOTELES")
        options = [
            "Crear Hotel",
            "Eliminar Hotel",
            "Ver Informacion de Hotel",
            "Modificar Hotel",
            "Listar Todos los Hoteles",
            "Volver al Menu Principal"
        ]
        print_menu(options)

        choice = get_choice(len(options))

        if choice == 1:
            print("\n--- Crear Hotel ---")
            hotel_id = input("ID del Hotel: ")
            name = input("Nombre: ")
            location = input("Ubicacion: ")
            try:
                rooms = int(input("Numero de habitaciones: "))
                hotel_manager.create_hotel(hotel_id, name, location, rooms)
            except ValueError:
                print("Error: El numero de habitaciones debe ser un entero")

        elif choice == 2:
            print("\n--- Eliminar Hotel ---")
            hotel_id = input("ID del Hotel a eliminar: ")
            hotel_manager.delete_hotel(hotel_id)

        elif choice == 3:
            print("\n--- Ver Informacion de Hotel ---")
            hotel_id = input("ID del Hotel: ")
            hotel_manager.display_hotel_info(hotel_id)

        elif choice == 4:
            print("\n--- Modificar Hotel ---")
            hotel_id = input("ID del Hotel: ")
            print("(Deje vacio para no modificar)")
            name = input("Nuevo nombre: ") or None
            location = input("Nueva ubicacion: ") or None
            rooms_str = input("Nuevo numero de habitaciones: ")
            rooms = int(rooms_str) if rooms_str else None
            hotel_manager.modify_hotel_info(hotel_id, name, location, rooms)

        elif choice == 5:
            print("\n--- Lista de Hoteles ---")
            if not hotel_manager.hotels:
                print("No hay hoteles registrados.")
            else:
                for hotel_id, hotel in hotel_manager.hotels.items():
                    available = hotel["rooms"] - hotel["reserved_rooms"]
                    print(f"  [{hotel_id}] {hotel['name']} - "
                          f"{hotel['location']} "
                          f"({available}/{hotel['rooms']} disponibles)")

        elif choice == 6:
            break

        input("\nPresione Enter para continuar...")


def customer_menu(customer_manager):
    """Customer management submenu."""
    while True:
        print_header("GESTION DE CLIENTES")
        options = [
            "Crear Cliente",
            "Eliminar Cliente",
            "Ver Informacion de Cliente",
            "Modificar Cliente",
            "Listar Todos los Clientes",
            "Volver al Menu Principal"
        ]
        print_menu(options)

        choice = get_choice(len(options))

        if choice == 1:
            print("\n--- Crear Cliente ---")
            customer_id = input("ID del Cliente: ")
            name = input("Nombre: ")
            email = input("Email: ")
            customer_manager.create_customer(customer_id, name, email)

        elif choice == 2:
            print("\n--- Eliminar Cliente ---")
            customer_id = input("ID del Cliente a eliminar: ")
            customer_manager.delete_customer(customer_id)

        elif choice == 3:
            print("\n--- Ver Informacion de Cliente ---")
            customer_id = input("ID del Cliente: ")
            customer_manager.display_customer_info(customer_id)

        elif choice == 4:
            print("\n--- Modificar Cliente ---")
            customer_id = input("ID del Cliente: ")
            print("(Deje vacio para no modificar)")
            name = input("Nuevo nombre: ") or None
            email = input("Nuevo email: ") or None
            customer_manager.modify_customer_info(customer_id, name, email)

        elif choice == 5:
            print("\n--- Lista de Clientes ---")
            if not customer_manager.customers:
                print("No hay clientes registrados.")
            else:
                for cust_id, cust in customer_manager.customers.items():
                    print(f"  [{cust_id}] {cust['name']} - {cust['email']}")

        elif choice == 6:
            break

        input("\nPresione Enter para continuar...")


def reservation_menu(reservation_manager):
    """Reservation management submenu."""
    while True:
        print_header("GESTION DE RESERVACIONES")
        options = [
            "Crear Reservacion",
            "Cancelar Reservacion",
            "Listar Todas las Reservaciones",
            "Volver al Menu Principal"
        ]
        print_menu(options)

        choice = get_choice(len(options))

        if choice == 1:
            print("\n--- Crear Reservacion ---")
            print("Clientes disponibles:")
            customers = reservation_manager.customer_manager.customers
            for cid, c in customers.items():
                print(f"  [{cid}] {c['name']}")
            print("Hoteles disponibles:")
            for hid, h in reservation_manager.hotel_manager.hotels.items():
                avail = h["rooms"] - h["reserved_rooms"]
                print(f"  [{hid}] {h['name']} ({avail} disponibles)")
            print()
            customer_id = input("ID del Cliente: ")
            hotel_id = input("ID del Hotel: ")
            reservation_manager.create_reservation(customer_id, hotel_id)

        elif choice == 2:
            print("\n--- Cancelar Reservacion ---")
            reservation_id = input("ID de la Reservacion: ")
            reservation_manager.cancel_reservation(reservation_id)

        elif choice == 3:
            print("\n--- Lista de Reservaciones ---")
            if not reservation_manager.reservations:
                print("No hay reservaciones registradas.")
            else:
                for res_id, res in reservation_manager.reservations.items():
                    cust = reservation_manager.customer_manager.customers.get(
                        res["customer_id"], {}
                    )
                    hotel = reservation_manager.hotel_manager.hotels.get(
                        res["hotel_id"], {}
                    )
                    cust_name = cust.get("name", "Desconocido")
                    hotel_name = hotel.get("name", "Desconocido")
                    print(f"  [{res_id}] {cust_name} -> {hotel_name}")

        elif choice == 4:
            break

        input("\nPresione Enter para continuar...")


def main():
    """Main function - Entry point of the CLI."""
    hotel_manager = Hotel()
    customer_manager = Customer()
    reservation_manager = Reservation()

    print_header("SISTEMA DE RESERVACIONES DE HOTEL")
    print("  Bienvenido al sistema de gestion de reservaciones")

    while True:
        print_header("MENU PRINCIPAL")
        options = [
            "Gestionar Hoteles",
            "Gestionar Clientes",
            "Gestionar Reservaciones",
            "Salir"
        ]
        print_menu(options)

        choice = get_choice(len(options))

        if choice == 1:
            hotel_menu(hotel_manager)
        elif choice == 2:
            customer_menu(customer_manager)
        elif choice == 3:
            reservation_menu(reservation_manager)
        elif choice == 4:
            print("\nGracias por usar el sistema. Hasta pronto!")
            break


if __name__ == "__main__":
    main()
