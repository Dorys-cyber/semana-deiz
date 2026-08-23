restaurante App - Semana 10

Estudiante: Dorys Jeaneth Torres  Guerreo

1. Descripción del sistema 

Sistema modular en Python que administra el menú de un restaurante e incorpora persistencia en JSON para mantener los datos de los productos tras cerrar el programa.

2. Estructura del Proyecto

restaurante_app/
├── datos/
│   └── productos.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
├── main.py
└── README.md

3. Responsabilidad de Componentes

producto.py: Clase Producto, validaciones y métodos to_dict() / from_dict().
usuario.py: Entidad Usuario (se mantiene en memoria).
archivo_servicio.py: Manejo exclusivo de lectura/escritura con json.load() y json.dump().
restaurante.py: Lógica de negocio (CRUD de productos en memoria).
main.py: Menú en consola y coordinación entre la lógica y la persistencia.

4. Explicación de funcionamiento de productos.json
Almacena los productos como una lista de diccionarios en codificación UTF-8. Es el medio de persistencia externa y no reemplaza los objetos del dominio en ejecución.

5. Flujo de Carga y Guardado

Carga: Al iniciar, main.py solicita a ArchivoServicio leer productos.json. Los registros válidos se convierten en objetos Producto mediante from_dict() y se entregan a Restaurante.

Guardado: Al registrar, actualizar o eliminar un producto, los objetos se convierten a diccionarios mediante to_dict() y ArchivoServicio los sobrescribe en productos.json.

6. Excepciones Controladas

FileNotFoundError: Permite el primer inicio sin archivo, creando una lista vacía.
json.JSONDecodeError: Gestiona archivos con JSON corrupto o con formato inválido.
PermissionError: Maneja la falta de permisos de lectura o escritura.
KeyError / ValueError: Captura datos faltantes o inválidos al reconstruir objetos, omitiendo el registro defectuoso sin detener la aplicación.

7. Instrucciones de ejecución del programa
Bash
cd restaurante_app
python main.py

8. Comprobación que los productos permanecen disponibles después de cerrar y volver a iniciar la aplicación

Se inició main.py y se registró un producto (ID: 1, Hamburgesa, $8.50).
Se verificó la escritura automática en datos/productos.json.
Se cerró la aplicación (Opción 6).
Se volvió a ejecutar main.py y se listaron los productos (Opción 1), confirmando la recuperación exitosa del registro guardado.
