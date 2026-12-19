import oracledb
from models.hospital import Hospital
class ServiceHospital:
    def __init__(self):
        self.connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")

    def getHospitales(self):
        sql = "select * from HOSPITAL"
        cursor = self.connection.cursor()
        cursor.execute(sql)
        hospitales = []
        for row in cursor:
            hospital = Hospital()
            hospital.id = row[0]
            hospital.nombre = row[1]
            hospital.direccion = row[2]
            hospital.telefono = row[3]
            hospital.camas = row[4]
            hospitales.append(hospital)
        cursor.close()
        return hospitales

    def buscarHospitalId(self, id):
        sql = "select * from HOSPITAL where hospital_cod = :id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id,))
        row = cursor.fetchone()
        hospital = Hospital()
        hospital.id = row[0]
        hospital.nombre = row[1]
        hospital.direccion = row[2]
        hospital.telefono = row[3]
        hospital.camas = row[4]
        cursor.close()
        return hospital

    def insertHospital(self, id, nombre, direccion, telefono, camas):
        sql = "insert into HOSPITAL values (:id, :nom, :dir, :tel, :camas)"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id, nombre, direccion, telefono, camas,))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def deleteHospitalId(self, id):
        sql = "delete from HOSPITAL where hospital_cod = :id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id,))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def updateHospitalId(self, id, nombre, direccion, telefono, camas):
        sql = "update HOSPITAL set nombre = :nom, direccion = :dir, telefono = :tel, num_cama = :camas where hospital_cod = :id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (nombre, direccion, telefono, camas, id, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def getHospitalLetraInicial(self, letra):
        patron = f"{letra}%"
        sql = "select * from HOSPITAL where nombre like :patron"
        cursor = self.connection.cursor()
        cursor.execute(sql, {"patron": patron})
        hospitales = []
        for row in cursor:
            hospital = Hospital()
            hospital.id = row[0]
            hospital.nombre = row[1]
            hospital.direccion = row[2]
            hospital.telefono = row[3]
            hospital.camas = row[4]
            hospitales.append(hospital)
        cursor.close()
        return hospitales
