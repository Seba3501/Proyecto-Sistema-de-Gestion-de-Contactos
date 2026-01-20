# Sistema de Gestion de Contactos

# Primero creo una lista para guardar los contactos
contactos = []

#Crear clase para los contactos

class Contacto:
    def __init__ (self, nombre, telefono, correo, direccion):
      self.nombre = nombre
      self.telefono = telefono
      self.correo = correo
      self.direccion = direccion

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Telefono: {self.telefono}")
        print(f"Correo: {self.correo}")
        print(f"Direccion: {self.direccion}")
        print("-" * 40)

# PARA VALIDAR QUE EL TELEFONO SEAN NUMEROS
def Pedir_Telefono (): 
    while True:
      telefono = (input("Ingrese el telefono del contacto: "))
      try:
        int(telefono) 
        return telefono
      except ValueError:
        print("El teléfono debe tener sólo números. Inténtalo nuevamente. ")

# Funcion para agregar un contacto
def agregar_contacto():
    print ("\n--- Agregar Nuevo Contacto ---")
    nombre = input("Ingrese el nombre del contacto: ")
    telefono = Pedir_Telefono ()    #UTILIZA VALIDACION
    correo = input("Ingrese el correo del contacto: ")
    direccion = input("Ingrese la direccion del contacto: ")

# Crear nueva instancia de contacto

    nuevo_contacto = Contacto(nombre, telefono, correo, direccion)
    contactos.append(nuevo_contacto)
    print("Contacto agregado exitosamente")

#Funcion logica para pruebas
def agregar_contacto_objeto(contacto):
  # Agrega un objeto Contacto a la lista global
    contactos.append(contacto)

# Funcion para ver todos los contactos
def ver_contactos():
  print("\n--- Lista de Contactos ---")
  if not contactos:
    print("No hay contactos registrados")
  else:
    for i, contacto in enumerate(contactos, 1):
      print(f"{i}:")
      contacto.mostrar_info()

# Funcion para buscar un contacto por nombre
def buscar_contacto():
  print("\n--- Buscar Contacto por Nombre ---")
  nombre_buscar = input("Ingrese el nombre a buscar: ")
  encontrados = buscar_contactos_por_nombre(nombre_buscar)

  if encontrados:
        print("Contactos encontrados:")
        for c in encontrados:
            c.mostrar_info()
  else:
        print("No se encontro ningun contacto con ese nombre")

#Funcion logica para pruebas
def buscar_contactos_por_nombre(nombre_parcial):
   '''Devuelve una lista de contactos cuyo nombre contiene nombre_parcial'''
   resultado = []
   for contacto in contactos:
      if nombre_parcial.lower() in contacto.nombre.lower():
         resultado.append(contacto)
   return resultado
    
#Funcion para buscar por telefono
def buscar_telefono():
  print("\n--- Buscar Contacto por Telefono ---")
  telefono_buscar = input("Ingrese el telefono a buscar: ")
  encontrado = False


  for contacto in contactos:
    if telefono_buscar in contacto.telefono:
      print ("Contacto encontrado")
      contacto.mostrar_info()
      encontrado = True

  if not encontrado:
      print("No se encontro ningun contacto con ese telefono")

#Funcion para editar un contacto
def editar_contacto():
  print("\n--- Editar Contacto ---")
  nombre_editar = input("Ingrese el nombre del contacto a editar: ")

  encontrado = False  
  for contacto in contactos:
    if contacto.nombre.lower() == nombre_editar.lower():
      encontrado = True
      print("Contacto encontrado, ¿qué desea editar?")
      print ("1. Nombre")
      print ("2. Telefono")
      print ("3. Correo")
      print ("4. Dirección")

      opcion = input("Ingrese el número de la opción que desea editar: ")

      if opcion == "1":
        contacto.nombre = input("Ingrese el nuevo nombre: ")
      elif opcion == "2":
        contacto.telefono = input("Ingrese el nuevo telefono: ")
      elif opcion == "3":
        contacto.correo = input("Ingrese el nuevo correo: ")
      elif opcion == "4":
        contacto.direccion = input("Ingrese la nueva direccion: ")

      print ("Contacto editado exitosamente")

    break
  
  if not encontrado:
    print("No se encontro ningun contacto con ese nombre")


# Funcion para eliminar un contacto

def eliminar_contacto():
  print("\n--- Eliminar Contacto ---")
  nombre_eliminar = input("Ingrese el nombre del contacto a eliminar: ")

  for i, contacto in enumerate(contactos):
    if contacto.nombre.lower() == nombre_eliminar.lower():
      contactos.pop(i)
      print("Contacto eliminado exitosamente")
      return

  print("No se encontro ningun contacto con ese nombre")

# Funcion para el menu principal
def menu():
  while True:
    print("\n" + "=" * 40)
    print("Sistema de Gestion de Contactos")
    print("=" * 40)
    print("1. Agregar Contacto")
    print("2. Ver Todos los Contactos")
    print("3. Buscar Contacto por Nombre")
    print("4. Buscar Contacto por Telefono")
    print("5. Editar Contacto")
    print("6. Eliminar Contacto")
    print("7. Salir")

    try:
        opcion = int(input("Ingrese una opcion: "))

        if opcion == 1:
            agregar_contacto()
        elif opcion == 2:
            ver_contactos()
        elif opcion == 3:
            buscar_contacto()
        elif opcion == 4:
            buscar_telefono()
        elif opcion == 5:
            editar_contacto()
        elif opcion == 6:
            eliminar_contacto()
        elif opcion == 7:
            print("\n Gracias por usar el Sistema de Gestion de Contactos")
            break
        else:
            print("Opcion no válida.")
    except ValueError:
       print("Por favor, elija una opcion válida.")
#
if __name__ == "__main__":
    menu()
