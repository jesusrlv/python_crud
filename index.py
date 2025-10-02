import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # tu usuario de MySQL
        password="",          # tu contraseña de MySQL
        database="crud_python"
    )

# CREATE
def crear_usuario():
    nombre = input("Ingresa el nombre: ")
    email = input("Ingresa el email: ")
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO usuarios (nombre, email) VALUES (%s, %s)", (nombre, email))
    conexion.commit()
    print("✅ Usuario creado con éxito")
    conexion.close()

# READ
def listar_usuarios():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM usuarios")
    registros = cursor.fetchall()
    if registros:
        print("\n📋 Lista de usuarios:")
        for fila in registros:
            print(f"ID: {fila[0]}, Nombre: {fila[1]}, Email: {fila[2]}")
    else:
        print("⚠️ No hay usuarios registrados.")
    conexion.close()

# UPDATE
def actualizar_usuario():
    id = input("Ingresa el ID del usuario a actualizar: ")
    email = input("Ingresa el nuevo email: ")
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("UPDATE usuarios SET email=%s WHERE id=%s", (email, id))
    conexion.commit()
    print("✏️ Usuario actualizado con éxito")
    conexion.close()

# DELETE
def borrar_usuario():
    id = input("Ingresa el ID del usuario a borrar: ")
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id=%s", (id,))
    conexion.commit()
    print("🗑️ Usuario borrado con éxito")
    conexion.close()

# Menú principal
def menu():
    while True:
        print("\n=== CRUD de Usuarios en Python + MySQL ===")
        print("1. Crear usuario")
        print("2. Listar usuarios")
        print("3. Actualizar usuario")
        print("4. Borrar usuario")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            crear_usuario()
        elif opcion == "2":
            listar_usuarios()
        elif opcion == "3":
            actualizar_usuario()
        elif opcion == "4":
            borrar_usuario()
        elif opcion == "5":
            print("👋 Saliendo del programa...")
            break
        else:
            print("❌ Opción inválida, intenta de nuevo.")

if __name__ == "__main__":
    menu()
