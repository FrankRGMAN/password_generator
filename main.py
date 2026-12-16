import sys

from generator.password_generator import (
    generate_password
)


def main():

    if len(sys.argv) < 2:
        print("Uso: python main.py <longitud>")
        return

    try:
        length = int(sys.argv[1])

        password = generate_password(length)

        print(
            f"Contraseña generada: {password}"
        )

    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
    