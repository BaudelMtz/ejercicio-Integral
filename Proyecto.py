class Persona:
    def __init__(self, nombre, edad, apellido_paterno, apellido_materno):
        self.__nombre = nombre
        self.__edad = edad
        self.__apellido_paterno = apellido_paterno
        self.__apellido_materno = apellido_materno

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, nueva_edad):
        self.__edad = nueva_edad

    @property
    def apellido_paterno(self):
        return self.__apellido_paterno

    @apellido_paterno.setter
    def apellido_paterno(self, nuevo_apellido):
        self.__apellido_paterno = nuevo_apellido

    @property
    def apellido_materno(self):
        return self.__apellido_materno

    @apellido_materno.setter
    def apellido_materno(self, nuevo_apellido):
        self.__apellido_materno = nuevo_apellido

    def mostrar_datos(self):
        print('Nombre:', self.__nombre)
        print('Edad:', self.__edad)
        print('Apellido Paterno:', self.__apellido_paterno)
        print('Apellido Materno:', self.__apellido_materno)


class Estudiante(Persona):
    def __init__(self, nombre, edad, apellido_paterno, apellido_materno, expediente, carrera, promedio):
        super().__init__(nombre, edad, apellido_paterno, apellido_materno)
        self.__expediente = expediente
        self.__carrera = carrera
        self.__promedio = promedio

    @property
    def expediente(self):
        return self.__expediente

    @expediente.setter
    def expediente(self, nuevo_expediente):
        self.__expediente = nuevo_expediente

    @property
    def carrera(self):
        return self.__carrera

    @carrera.setter
    def carrera(self, nueva_carrera):
        self.__carrera = nueva_carrera

    @property
    def promedio(self):
        return self.__promedio

    @promedio.setter
    def promedio(self, nuevo_promedio):
        self.__promedio = nuevo_promedio


class Profesor(Persona):
    def __init__(self, nombre, edad, apellido_paterno, apellido_materno, num_empleado, area_docente):
        super().__init__(nombre, edad, apellido_paterno, apellido_materno)
        self.__num_empleado = num_empleado
        self.__area_docente = area_docente

    @property
    def num_empleado(self):
        return self.__num_empleado

    @num_empleado.setter
    def num_empleado(self, nuevo_num):
        self.__num_empleado = nuevo_num

    @property
    def area_docente(self):
        return self.__area_docente

    @area_docente.setter
    def area_docente(self, nueva_area):
        self.__area_docente = nueva_area


class Investigador(Persona):
    def __init__(self, nombre, edad, apellido_paterno, apellido_materno, linea_investigacion, publicaciones):
        super().__init__(nombre, edad, apellido_paterno, apellido_materno)
        self.__linea_investigacion = linea_investigacion
        self.__publicaciones = publicaciones

    @property
    def linea_investigacion(self):
        return self.__linea_investigacion

    @linea_investigacion.setter
    def linea_investigacion(self, nueva_linea):
        self.__linea_investigacion = nueva_linea

    @property
    def publicaciones(self):
        return self.__publicaciones

    @publicaciones.setter
    def publicaciones(self, nuevas_publicaciones):
        self.__publicaciones = nuevas_publicaciones


class ProfesorInvestigador(Profesor, Investigador):
    def __init__(self, nombre, edad, apellido_paterno, apellido_materno,
                 num_empleado, area_docente, linea_investigacion, publicaciones):
        Profesor.__init__(self, nombre, edad, apellido_paterno, apellido_materno, num_empleado, area_docente)
        Investigador.__init__(self, nombre, edad, apellido_paterno, apellido_materno, linea_investigacion,
                              publicaciones)


class ControlAcademico:
    def mostrar_datos_estudiante(self, lista_estudiante):
        if len(lista_estudiante) == 0:
            print('\nNo hay estudiantes registrados')
            return
        for estudiante in lista_estudiante:
            print('\nDATOS DEL ESTUDIANTE')
            estudiante.mostrar_datos()
            print('Numero de expediente:', estudiante.expediente)
            print('Carrera Profesional:', estudiante.carrera)
            print('Promedio del Estudiante:', estudiante.promedio)

    def cambiar_datos_estudiante(self, lista_estudiante, expediente, nueva_carrera, nuevo_promedio):
        for estudiante in lista_estudiante:
            if estudiante.expediente == expediente:
                estudiante.carrera = nueva_carrera
                estudiante.promedio = nuevo_promedio
                print('\nLos datos del estudiante han sido cambiados')
                return
        print('\nNo se encontro un estudiante con ese expediente')

    def mostrar_datos_profesor_investigador(self, lista_profesor_investigador):
        if len(lista_profesor_investigador) == 0:
            print('\nNo hay profesores investigadores registrados')
            return
        for profesor in lista_profesor_investigador:
            print('\nDATOS DEL PROFESOR INVESTIGADOR')
            profesor.mostrar_datos()
            print('Numero de Empleado:', profesor.num_empleado)
            print('Area Docente:', profesor.area_docente)
            print('Linea de Investigacion:', profesor.linea_investigacion)
            print('Cantidad de Publicaciones:', profesor.publicaciones)

    def cambiar_datos_profesor(self, lista_profesor_investigador, num_empleado,
                               new_area_docente, new_linea_investigacion, new_cantidad_publicaciones):
        for profesor in lista_profesor_investigador:
            if profesor.num_empleado == num_empleado:
                profesor.area_docente = new_area_docente
                profesor.linea_investigacion = new_linea_investigacion
                profesor.publicaciones = new_cantidad_publicaciones
                print('\nLos datos del profesor investigador han sido actualizados')
                return
        print('\nNo se encontro un profesor con ese numero de empleado')


class Libro:
    def __init__(self, titulo, autor, numpaginas, disponible):
        self.__titulo = titulo
        self.__autor = autor
        self.__numpaginas = numpaginas
        self.__disponible = disponible

    @property
    def titulo(self):
        return self.__titulo

    @titulo.setter
    def titulo(self, nuevotitulo):
        self.__titulo = nuevotitulo

    @property
    def autor(self):
        return self.__autor

    @autor.setter
    def autor(self, nuevoautor):
        self.__autor = nuevoautor

    @property
    def numpaginas(self):
        return self.__numpaginas

    @numpaginas.setter
    def numpaginas(self, nuevonumpaginas):
        self.__numpaginas = nuevonumpaginas

    @property
    def disponible(self):
        return self.__disponible

    @disponible.setter
    def disponible(self, nuevodisponible):
        self.__disponible = nuevodisponible


class Biblioteca:
    lista_libros = []

    def nuevo_libro(self, libro):
        if libro.numpaginas > 0:
            Biblioteca.lista_libros.append(libro)
            print('Se agrego un nuevo libro')
        else:
            print('Error: Libros con 0 paginas o menos no pueden ser registrados')

    def mostrar_libro(self):
        for i, libro in enumerate(Biblioteca.lista_libros, start=1):
            print(f'\nLibro numero {i}')
            print('Titulo:', libro.titulo)
            print('Autor:', libro.autor)
            print('Paginas:', libro.numpaginas)
            print('Disponible:', 'Si' if libro.disponible else 'No')

    def cambiar_estado(self, numero, nueva_d):
        libro_seleccionado = Biblioteca.lista_libros[numero - 1]
        libro_seleccionado.disponible = nueva_d
        print("El libro cambio en disponibilidad")


class Vehiculo:
    def __init__(self, marca, consumo_km):
        self.marca = marca
        self.consumo_km = consumo_km

    def mostrar_informacion(self):
        print(f'Marca vehiculo: {self.marca}')

    def calcular_costo_viaje(self, distancia, costo):
        pass


class Automovil(Vehiculo):
    def calcular_costo_viaje(self, distancia, costo):
        return (distancia * self.consumo_km) * costo


class Motocicleta(Vehiculo):
    def calcular_costo_viaje(self, distancia, costo):
        return (distancia * self.consumo_km) * costo


class Camion(Vehiculo):
    def __init__(self, marca, consumo_km, costo_extra):
        super().__init__(marca, consumo_km)
        self.costo_extra = costo_extra

    def calcular_costo_viaje(self, distancia, costo):
        costo_base = (distancia * self.consumo_km) * costo
        return costo_base + self.costo_extra


def mostrar_vehiculos(lista_vehiculos):
    if len(lista_vehiculos) == 0:
        print('\nNo hay vehiculos registrados')
        return
    for vehiculo in lista_vehiculos:
        print('\nDATOS DEL VEHICULO')
        vehiculo.mostrar_informacion()
        print('Consumo por km:', vehiculo.consumo_km)
        if isinstance(vehiculo, Camion):
            print('Costo extra:', vehiculo.costo_extra)


def calcular_costo_todos(lista_vehiculos, distancia, costo):
    if len(lista_vehiculos) == 0:
        print('\nNo hay vehiculos registrados')
        return
    print(f'\nCALCULO DE COSTOS PARA {distancia} KM A ${costo} POR LITRO')
    for vehiculo in lista_vehiculos:
        vehiculo.mostrar_informacion()
        costo_viaje = vehiculo.calcular_costo_viaje(distancia, costo)
        print(f'El costo del viaje: ${costo_viaje:.2f}\n')


def menu_opciones():
    print('\n--- MENU DE OPCIONES ---')
    print('1 - Gestion Academica')
    print('2 - Biblioteca')
    print('3 - Transporte')
    print('4 - Salir')


def menu_opcionesGestionAcademica():
    print('\n--- MENU DE OPCIONES GESTION ACADEMICA ---')
    print('1 - Registrar los datos del estudiante')
    print('2 - Mostrar los datos del estudiante')
    print('3 - Cambiar datos del estudiante')
    print('4 - Registrar Profesor Investigador')
    print('5 - Mostrar registro Profesor Investigador')
    print('6 - Modificar los datos del profesor investigador')
    print('7 - Salir del sistema')


def menu_opcionesBiblioteca():
    print('\n--- MENU DE OPCIONES BIBLIOTECA ---')
    print('1 - Registrar un nuevo libro')
    print('2 - Mostrar lista de libros')
    print('3 - Cambiar el estado de un libro')
    print('4 - Salir')


def menu_opcionesVehiculos():
    print('\n--- MENU DE OPCIONES TRANSPORTE ---')
    print('1 - Registrar Automovil')
    print('2 - Registrar Motocicleta')
    print('3 - Registrar Camion')
    print('4 - Mostrar vehiculos registrados')
    print('5 - Calcular costo de viaje para todos los vehiculos')
    print('6 - Salir del sistema')


lista_estudiante = []
lista_profesor_investigador = []
lista_vehiculos = []

if __name__ == "__main__":
    while True:
        menu_opciones()
        opcion = input("Ingresa una accion: ")

        if opcion == "1":
            control = ControlAcademico()
            while True:
                menu_opcionesGestionAcademica()
                opcionGA = input('Ingresa la opcion: ')

                if opcionGA == '1':
                    nombre = input('Ingresa el nombre: ')
                    edad = int(input('Ingresa la edad: '))
                    ap = input('Ingresa Apellido Paterno: ')
                    am = input('Ingresa Apellido Materno: ')
                    expediente = input('Ingresa el numero de expediente: ')

                    existe = False
                    for e in lista_estudiante:
                        if e.expediente == expediente:
                            existe = True
                    if existe:
                        print('\nError: Ese expediente ya existe')
                        continue

                    carrera = input('Ingresa la carrera: ')
                    promedio = float(input('Ingresa el promedio: '))
                    if promedio < 0 or promedio > 10:
                        print('\nError: El promedio debe estar entre 0 y 10')
                        continue

                    lista_estudiante.append(Estudiante(nombre, edad, ap, am, expediente, carrera, promedio))
                    print('\nEstudiante registrado!')

                elif opcionGA == '2':
                    control.mostrar_datos_estudiante(lista_estudiante)

                elif opcionGA == '3':
                    if len(lista_estudiante) == 0:
                        print('\nNo hay estudiantes')
                    else:
                        exp = input('Expediente a buscar: ')
                        car = input('Nueva carrera: ')
                        pro = float(input('Nuevo promedio: '))
                        if pro < 0 or pro > 10:
                            print('\nError: Promedio invalido')
                            continue
                        control.cambiar_datos_estudiante(lista_estudiante, exp, car, pro)

                elif opcionGA == '4':
                    nombre = input('Nombre: ')
                    ap = input('Apellido Paterno: ')
                    am = input('Apellido Materno: ')
                    edad = int(input('Edad: '))
                    num_emp = input('Numero de empleado: ')

                    existe = False
                    for p in lista_profesor_investigador:
                        if p.num_empleado == num_emp:
                            existe = True
                    if existe:
                        print('\nError: Ese numero de empleado ya existe')
                        continue

                    area = input('Area docente: ')
                    linea = input('Linea investigacion: ')
                    pub = int(input('Cantidad publicaciones: '))
                    if pub < 0:
                        print('\nError: No puede ser negativo')
                        continue

                    lista_profesor_investigador.append(
                        ProfesorInvestigador(nombre, edad, ap, am, num_emp, area, linea, pub))
                    print('\nProfesor registrado!')

                elif opcionGA == '5':
                    control.mostrar_datos_profesor_investigador(lista_profesor_investigador)

                elif opcionGA == '6':
                    if len(lista_profesor_investigador) == 0:
                        print('\nNo hay registros')
                    else:
                        num = input('Numero de empleado: ')
                        area = input('Nueva area: ')
                        linea = input('Nueva linea: ')
                        pub = int(input('Nuevas publicaciones: '))
                        control.cambiar_datos_profesor(lista_profesor_investigador, num, area, linea, pub)

                elif opcionGA == '7':
                    break

        elif opcion == '2':
            biblioteca = Biblioteca()
            while True:
                menu_opcionesBiblioteca()
                opcionB = input("Ingresa una accion: ")

                if opcionB == "1":
                    titulo = input('Titulo: ')
                    autor = input('Autor: ')
                    paginas = int(input('Paginas: '))
                    disp = input('¿Disponible? (si/no): ')
                    disp_bool = True if disp.lower() == 'si' else False
                    biblioteca.nuevo_libro(Libro(titulo, autor, paginas, disp_bool))

                elif opcionB == "2":
                    biblioteca.mostrar_libro()

                elif opcionB == "3":
                    if len(Biblioteca.lista_libros) == 0:
                        print('Biblioteca vacia')
                    else:
                        biblioteca.mostrar_libro()
                        num = int(input("Numero de libro: "))
                        if 0 < num <= len(Biblioteca.lista_libros):
                            resp = input("¿Disponible? (si/no): ")
                            biblioteca.cambiar_estado(num, True if resp.lower() == 'si' else False)
                        else:
                            print("Error: No existe")

                elif opcionB == "4":
                    break

        elif opcion == '3':
            while True:
                menu_opcionesVehiculos()
                opcionV = input('Ingresa la opcion: ')

                if opcionV == '1':
                    marca = input('Marca: ')
                    cons = float(input('Consumo por km: '))
                    if cons <= 0:
                        print('Error: Debe ser mayor a 0')
                        continue
                    lista_vehiculos.append(Automovil(marca, cons))

                elif opcionV == '2':
                    marca = input('Marca: ')
                    cons = float(input('Consumo por km: '))
                    if cons <= 0:
                        print('Error: Debe ser mayor a 0')
                        continue
                    lista_vehiculos.append(Motocicleta(marca, cons))

                elif opcionV == '3':
                    marca = input('Marca: ')
                    cons = float(input('Consumo por km: '))
                    if cons <= 0:
                        print('Error: Debe ser mayor a 0')
                        continue
                    extra = float(input('Costo extra: '))
                    lista_vehiculos.append(Camion(marca, cons, extra))

                elif opcionV == '4':
                    mostrar_vehiculos(lista_vehiculos)

                elif opcionV == '5':
                    dist = float(input('Distancia (km): '))
                    precio = float(input('Precio litro: '))
                    calcular_costo_todos(lista_vehiculos, dist, precio)

                elif opcionV == '6':
                    break

        elif opcion == '4':
            print('Saliendo del sistema...')
            break