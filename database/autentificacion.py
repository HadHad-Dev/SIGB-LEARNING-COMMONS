from database.conexion import obtener_conexion


def autenticar_usuario(institutional_id, password: str):
    conexion = obtener_conexion()
    if conexion is None:
        return None, "No se pudo conectar a la base de datos."

    cursor = conexion.cursor(dictionary=True)
    try:
        sql = """
            SELECT user_id, institutional_id, full_name, user_type, department_area, major, quarter, teacher_type
            FROM `user`
            WHERE institutional_id = %s
              AND password = %s
              AND password IS NOT NULL
        """
        cursor.execute(sql, (institutional_id, password))
        usuario = cursor.fetchone()

        if not usuario:
            return None, "ID institucional o contraseña incorrectos."

        return usuario, None
    finally:
        cursor.close()
        conexion.close()