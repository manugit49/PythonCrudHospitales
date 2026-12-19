import pymysql
from models.hospital import Hospital
class ServiceHospital:
    def __init__(self):
        self.connection = pymysql.connect(host='localhost',port=3306,user='root',password='mysql',
                database='hospital')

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
        sql = "select * from HOSPITAL where hospital_cod = %s"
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
        sql = "insert into HOSPITAL values (%s, %s, %s, %s, %s)"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id, nombre, direccion, telefono, camas,))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def deleteHospitalId(self, id):
        sql = "delete from HOSPITAL where hospital_cod = %s"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id,))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def updateHospitalId(self, id, nombre, direccion, telefono, camas):
        sql = "update HOSPITAL set nombre = %s, direccion = %s, telefono = %s, num_cama = %s where hospital_cod = %s"
        cursor = self.connection.cursor()
        cursor.execute(sql, (nombre, direccion, telefono, camas, id, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def getHospitalLetraInicial(self, letra):
            patron = f"{letra}%"
            sql = "select * from HOSPITAL where nombre like %s"
            cursor = self.connection.cursor()
            cursor.execute(sql, (patron, ))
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