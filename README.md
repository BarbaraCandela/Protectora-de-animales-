# Sistema de gestión y seguimiento de animales en una protectora

Aplicación web en desarrollo para apoyar la gestión de una protectora de animales. El proyecto se construye de forma iterativa: el primer sprint se centra en la administración de cuentas de usuario y los siguientes ampliarán el sistema con la gestión de la protectora y sus animales.

## Estado del proyecto

**Sprint 1 completado.** En esta iteración se implementaron las cinco historias de usuario previstas para gestionar las cuentas.
## Funcionalidades implementadas

- **Inicio de sesión:** acceso con nombre de usuario y contraseña. Si las credenciales no son válidas o la cuenta no existe, se muestra un error y no se inicia sesión.
- **Creación de cuentas:** administración puede crear cuentas con nombre, apellidos, DNI y rol. El sistema genera un nombre de usuario único y una contraseña inicial. No permite guardar campos obligatorios vacíos ni un DNI ya registrado.
- **Consulta de cuentas:** administración puede consultar el listado de cuentas y la ficha individual, que muestra nombre, apellidos, nombre de usuario y rol.
- **Actualización de cuentas y permisos:** administración puede actualizar los datos y el rol. También puede solicitar el restablecimiento de la contraseña.
- **Baja lógica de cuentas:** una cuenta se puede marcar como inactiva. Sus datos se conservan, pero ya no puede iniciar sesión.

## Tecnologías

- Python y Django para el desarrollo web.
- HTML para las plantillas de la interfaz.
- Base de datos para almacenar las cuentas y sus estados.
