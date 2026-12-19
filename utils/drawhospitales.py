def dibujarHospitales(hospitales):
    for hosp in hospitales:
            print(f"{hosp.id} - {hosp.nombre} - {hosp.direccion} - {hosp.telefono} - {hosp.camas}")