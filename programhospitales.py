from services.servicehospitalesmysql import ServiceHospital
#from services.servicehospitalesoracle import ServiceHospital
print("Programa para crud en hospitales")
service = ServiceHospital()
print("1. Mostrar todos los hospitales")
print("2. Buscar un hospital por su ID")
print("3. Insertar un nuevo hospital")
print("4. Eliminar un hospital por su ID")
print("5. Modificar un hospital por su ID")
print("6. Buscar hospitales que empiecen por una letra insertada")
print("Seleccione una opcion")
opcion = int(input())
if (opcion == 1):
    hospitales = service.getHospitales()
    for hosp in hospitales:
        print(f"{hosp.id} - {hosp.nombre} - {hosp.direccion} - {hosp.telefono} - {hosp.camas}")
elif (opcion == 2):
    id = int(input("Ingrese el ID del hospital: "))
    hospital = service.buscarHospitalId(id)
    print(f"{hospital.id} - {hospital.nombre} - {hospital.direccion} - {hospital.telefono} - {hospital.camas}")
elif (opcion == 3):
    id = int(input("ID del nuevo hospital: "))
    nombre = input("Nombre del nuevo hospital: ")
    direccion = input("Dirección del nuevo hospital: ")
    telefono = input("Teléfono del nuevo hospital: ")
    camas = int(input("Numero de camas del nuevo hospital: "))
    respuesta = service.insertHospital(id, nombre, direccion, telefono, camas)
    print(f"Registros insertados: {respuesta}")
elif (opcion == 4):
    id = int(input("ID del hospital a eliminar: "))
    respuesta = service.deleteHospitalId(id)
    print(f"Registros eliminados: {respuesta}")
elif (opcion == 5):
    id = int(input("ID del hospital a modificar: "))
    nombre = input("Nombre del hospital: ")
    direccion = input("Dirección del hospital: ")
    telefono = input("Teléfono del hospital: ")
    camas = int(input("Numero de camas del hospital: "))
    respuesta = service.updateHospitalId(id, nombre, direccion, telefono, camas)
    print(f"Registros actualizados: {respuesta}")
elif (opcion == 6):
    letra = input("Letra inicial del nombre de hospital: ")
    hospitales = service.getHospitalLetraInicial(letra)
    for hosp in hospitales:
        print(f"{hosp.id} - {hosp.nombre} - {hosp.direccion} - {hosp.telefono} - {hosp.camas}")
print("Fin de programa")