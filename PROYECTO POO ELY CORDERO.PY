TODOS_LOS_EMPLEADOS = {}
TODOS_LOS_PROYECTOS = {}

def ID_generador():
    base = 1000
    return str ( base + len(TODOS_LOS_EMPLEADOS))

class empleado:

    def __init__(self, nombre:str, salario_base: float):

        id_candidato = ID_generador()
        while id_candidato in TODOS_LOS_EMPLEADOS:
            id_candidato = ID_generador()

        self.id_empleado = id_candidato
        self.nombre = nombre
        self.salario_base = salario_base
        self.proyectos_asignados = []

        TODOS_LOS_EMPLEADOS[id_candidato] = self

    def calcular_salario(self):
        raise NotImplementedError

    def limite_proyecto(self):
        return 0

    def mostrar_informacion(self):
        salario = self.calcular_salario()
        print (f"FICHA COMPLETA ({self.__class__.__name__})")
        print (f"ID :{self.id_empleado}")
        print (f"Nombre : {self.nombre}")
        print (f"salario base: ${self.salario_base:.2f}")
        print (f"Salario total : ${salario:.2f},(Base + Bono)")
        print (f"Proyectos activos: {len(self.proyectos_asignados)}, (limited: {self.limite_proyecto()})")

    def asignar_proyecto(self, proyecto):
        if len(self.proyectos_asignados) >= self.limite_proyecto():
            print(f"Error: {self.nombre} ha exedido el limite de proyectos ({self.limite_proyecto()}) en los que puede participar")
            return
        
        if proyecto in self.proyectos_asignados:
            print (f"Esta persona {self.nombre} ya se encuentra asignado a este proyecto")
            return

        self.proyectos_asignados.append(proyecto)
        print(f"Proyecto asignado a {self.nombre}")

class desarrollador(empleado):

    def __init__(self, nombre: str, salario_base: float, cargo_principal: str, nivel: str):
        super().__init__(nombre, salario_base)
        self.cargo_principal = cargo_principal
        self.nivel = nivel

    def limite_proyecto(self):
        return 3
    
    def calcular_salario(self):
        bono = 0.0
        if self.nivel == "junior":
            bono = 200
        elif self.nivel == "semisenior":
            bono = 500
        elif self.nivel == "senior":
            bono = 1000
        return self.salario_base + bono
    
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f" Nivel: {self.nivel}")
        print(f" Cargo principal: {self.cargo_principal}")

class diseñador(empleado):

    def __init__(self, nombre: str, salario_base: float, herramientas: list):
        super().__init__(nombre, salario_base)
        self.herramientas = herramientas

    def limite_proyecto(self):
        return 2
    
    def calcular_salario(self):
        bono_herramienta = 0.0
        conteo_herramientas_clave = 0

        herramientas_clave = ["photoshop", "ilustrator", "figma", "sketch"]

        for herramienta in self.herramientas:
            if herramienta in herramientas_clave:
                bono_herramienta += 100
                conteo_herramientas_clave += 1

            if conteo_herramientas_clave >=3 :
                bono_herramienta += 400

        return self.salario_base + bono_herramienta
        
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"herramientas conocidas: {','.join(self.herramientas)}")
        print(f" bono por herramientas ${self.calcular_salario()- self.salario_base:.2f}")

class gerente(empleado):

    def __init__(self, nombre: str, salario_base: float, departamento: str):
        super().__init__(nombre, salario_base)
        self.departamento = departamento
        self.equipo = []

    def limite_proyecto(self):
        return 0
    
    def agregar_al_equipo(self, empleado):

        if isinstance(empleado, desarrollador) or isinstance (empleado, diseñador):
            if empleado not in self.equipo:
                self.equipo.append(empleado)
                print(f"{empleado.nombre} agregado al equipo del gerente {self.nombre}")
            else:
                print(f"{empleado.nombre} ya esta en el equipo")
        else:
            print(f" error solo se pueden agregar desarrolladores o diseñadores al equipo de un gerente")

    def calcular_salario(self):
        total_salarios_equipo = sum(miembro.calcular_salario()for miembro in self.equipo)
        bono_gerente = total_salarios_equipo * 0.15
        return self.salario_base + bono_gerente
    
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"departamento: {self.departamento}")
        print(f"miembros del equipo: {len(self.equipo)}")
        if self.equipo:
            nombres = [m.nombre for m in self.equipo]
            print(f" equipo {', '.join(nombres)}")

class proyecto:

    def __init__(self, nombre: str, presupuesto: float):
        self.nombre = nombre
        self.presupuesto = presupuesto
        self.empleados = []

    def costo_total(self):
        costo = 0.0
        for empleado in self.empleados:
            costo += empleado.calcular_salario()
        return costo
    
    def viabilidad(self):
        limite_costo = self.presupuesto * 0.70
        costo_actual = self.costo_total()

        print(f" viabilidad del proyecto : {self.nombre}")
        print(f" presupuesto toal: ${self.presupuesto:.2f}")
        print(f" limite de costo (70%): ${limite_costo:.2f}")
        print(f" costo actual del equipo: ${costo_actual:.2f}")

        if costo_actual <= limite_costo:
            print(" el proyecto es viable")
            return True
        else:
            print (" el proyecto no es viable, excede el limite de costo")
            return False
        
    def agregar_empleado(self, empleado):

        if empleado in self.empleados:
            print(f"adventencia: {empleado.nombre} ya esta asignado al proyecto {self.nombre}")
            return
        
        if len(empleado.proyectos_asignados) >= empleado.limite_proyecto():
            print(f" error: {empleado.nombre} (ID: {empleado.id_empleado}) ha excedido su limite de proyectos ({empleado.limite_proyecto()})")
            return
        
        self.empleados.append(empleado)
        empleado.asignar_proyecto(self.nombre)
        print(f"{empleado.nombre} agregado al proyecto {self.nombre}")

def ingresar_empleado():
    print (" Ingreso de un nuevo empleado")
    nombre = input("ingrese el nombre: ")
    salario_base = float(input("ingrese el salario base con dos desimales (ej: 1000.00):"))

    print("selecione el cargo del empleado: ")
    print("1 Desarrollador")
    print("2 Gerente")
    print("3 Diseñador")

    tipo_empleado_opcion = int(input("ingrese la opcion: "))

    if tipo_empleado_opcion == 1:

        cargo_principal = " "
        nivel = " "

        while True:
            print(" selecione el cargo del desarrollador")
            print("1. backend")
            print("2. frontend")
            print("3. fullstack")
            opcion_cargo = int(input("ingrese la opcion de cargo"))

            if opcion_cargo == 1:
                cargo_principal = "backend"
                break
            elif opcion_cargo == 2 :
                cargo_principal = "frontend"
                break
            elif opcion_cargo == 3:
                cargo_principal = "fullstack"
                break
            else:
                print("opcion de cargo invalidad. vuelva a ingresar la opcion")

        while True:
            print(" selecione el nivel")
            print("1. junior")
            print("2. semisenior")
            print("3. senior")
            opcion_nivel = int(input("ingrese la opcion de nivel: "))

            if opcion_nivel == 1:
                nivel = "junior"
                break
            elif opcion_nivel == 2:
                nivel = "semisenior"
                break
            elif opcion_nivel == 3:
                nivel = "senior"
                break
            else:
                print("opcion de nivel invalidad")
                
        nuevo_empleado = desarrollador(nombre, salario_base, cargo_principal, nivel)
        nuevo_empleado.mostrar_informacion

    elif tipo_empleado_opcion == 3:

        opcines_herramientas = {
            1: "Photoshop",
            2: "Illustrator",
            3: "Figma",
            4: "Sketch",
        }

        herramientas_seleccionadas = []
        print(" seleccion de herramientas ")

        while True:
            print("herramientas actuales:",",".join(herramientas_seleccionadas) if herramientas_seleccionadas else "ninguna")
            print(" seleccione una herramienta a agregar:")

            for codigo, nombre_herramienta in opcines_herramientas.items():
                print(f"{codigo} - {nombre_herramienta}")
            print("0 - terminar y crear empleado")

            codigo_ingresado = int(input("ingrese el codigo (0 a 5): "))
            if codigo_ingresado == 0:
                break
            elif codigo_ingresado in opcines_herramientas:
                nombre_herramienta = opcines_herramientas[codigo_ingresado]

                if nombre_herramienta not in herramientas_seleccionadas:
                    herramientas_seleccionadas.append(nombre_herramienta)
                    print(f"se agrego {nombre_herramienta}")
                else:
                    print(f"{nombre_herramienta} ya esta en la lista")
            else:
                print(f" opcion no reconocida. intete de nuevo")

        nuevo_empleado = diseñador(nombre, salario_base, herramientas_seleccionadas)
        nuevo_empleado.mostar_informacion()

    elif tipo_empleado_opcion == 2:    
        departamento = input("ingrese el departametno el cual esta acargo (UX/UI)")
        nuevo_empleado = gerente(nombre, salario_base, departamento)
        nuevo_empleado.mostrar_informacion()

    else:
        print("tipo de empleado no reconocido, volviendo la menu principal")

def buscar_empleado():
    print(" buscar empleado")
    id_busqueda = input("ingrese el ID del empleado ejemplo 1001, 1002:")

    if id_busqueda in TODOS_LOS_EMPLEADOS:
        empleado_encontrado = TODOS_LOS_EMPLEADOS[id_busqueda]
        empleado_encontrado.mostrar_informacion()
    else:
        print(f"error el id{id_busqueda} no fue encontrado en el sistema")

def ingresar_proyecto():
    print(" creacion de nuevo proyecto")
    nombre_proyecto = input("ingrese el nombre del proyecto: ")
    presupuesto_proyecto = float(input("ingrese el presupuesto total ejemplo: 10000.00"))
    
    if nombre_proyecto in TODOS_LOS_PROYECTOS:
        print(f" error: el proyecto {nombre_proyecto} ya existe")
        return

    nuevo_proyecto = proyecto(nombre_proyecto, presupuesto_proyecto)
    TODOS_LOS_PROYECTOS[nombre_proyecto] = nuevo_proyecto
    print(f"proyecto {nombre_proyecto} creado con exito")

def asignar_empleado_a_proyecto_interfaz():
    print(" asignar empleado a proyecto")
    if not TODOS_LOS_EMPLEADOS or not TODOS_LOS_PROYECTOS:
        print("error : asegurese de tener empleados y proyectos ")
        return
    id_empleado = input("ingrese el id del empleado a asignar: ")
    nombre_proyecto = input("ingrese el nombre del proyecto: ")

    if id_empleado not in TODOS_LOS_EMPLEADOS:
        print(f"error empleado con id {id_empleado} no encontrado")
        return
    if nombre_proyecto not in TODOS_LOS_PROYECTOS:
        print(f"error proyecto {nombre_proyecto} no encontrado")
        return
    
    empleado = TODOS_LOS_EMPLEADOS[id_empleado]
    proyecto = TODOS_LOS_PROYECTOS[nombre_proyecto]
    proyecto.agregar_empleado(empleado)

def revisar_viabilidad_interfaz():
    print(" revisar viabilidad")
    if not TODOS_LOS_PROYECTOS:
        print("error no hay proyectos creados para revisar")
        return
    nombre_proyecto = input("ingrese el nombre del proyecto a revisar")
    if nombre_proyecto in TODOS_LOS_PROYECTOS:
        proyecto = TODOS_LOS_PROYECTOS[nombre_proyecto]
        proyecto.viabilidad()
    else:
        print(f" error proyecto {nombre_proyecto} no encontrado")

def ejecutar_sistema():
    while True:
        print(" Sistema de gestion rrhh")
        print(" ingrese la opcion que desea hacer")
        print("1. ingrese nuevo empleado")
        print("2. buscar empleado por ID")
        print("3. crear nuevo proyecto")
        print("4. asignar empleado a proyecto")
        print("5. revisar viabilidad de proyecto")
        print("6. salir del sistema")
        opcion = int(input("ingrese la opcion: "))
        if opcion == 1:
            ingresar_empleado()
        elif opcion == 2:
            buscar_empleado()
        elif opcion == 3:
            ingresar_proyecto()
        elif opcion == 4:
            asignar_empleado_a_proyecto_interfaz()
        elif opcion == 5:
            revisar_viabilidad_interfaz()
        elif opcion == 6:
            print("saliendo del sistema, que tenga un excelente dia")
            break
        else:
            print("opcion invalida")

ejecutar_sistema()