# Proyecto: API JSONPlaceholder

Este proyecto consume [JSONPlaceholder](https://jsonplaceholder.typicode.com), una API pública de prueba. Permite practicar solicitudes HTTP con distintos grupos de datos.

> **Estado del proyecto:** los seis grupos (`posts`, `comments`, `albums`, `photos`, `todos` y `users`) tienen implementado su flujo CRUD completo (GET todos, GET por ID, POST, PUT y DELETE).

---

## Ejecutar la aplicación

Se requiere Python y las dependencias `requests` y `prettytable`. Si no están instaladas en el intérprete seleccionado, instalar con:

```bash
python -m pip install requests prettytable
```

Iniciar la aplicación desde la carpeta del proyecto:

```bash
python main.py
```

El menú principal permite seleccionar uno de estos grupos:

1. `posts`
2. `comments`
3. `albums`
4. `photos`
5. `todos`
6. `users`

Cada grupo abre un submenú con las operaciones CRUD y la opción 6 permite regresar al menú principal. La opción 0 del menú principal cierra la aplicación.

<div style="page-break-after: always;"></div>

---

## Ejemplo implementado: `posts`

Al seleccionar `posts`, se muestran las operaciones:

| Opción | Método HTTP | Operación |
| --- | --- | --- |
| 1 | GET | Consulta y muestra todas las publicaciones. |
| 2 | GET | Solicita un ID entre 1 y 100 y muestra esa publicación. |
| 3 | POST | Solicita los datos y crea una publicación de prueba. |
| 4 | PUT | Solicita los datos y actualiza una publicación de prueba. El ID ingresado debe estar entre 1 y 100. |
| 5 | DELETE | Solicita el ID y elimina una publicación de prueba. |
| 6 | — | Sale del submenú. |

El código de referencia está organizado así:

| Archivo | Responsabilidad |
| --- | --- |
| `auxiliares/urls.py` | Define las URLs de los recursos de la API. |
| `auxiliares/menus.py` | Define las opciones numéricas del menú principal. |
| `presentación/menu_api.py` | Muestra el menú principal y el submenú de `posts`. |
| `presentación/presentacion_posts.py` | Solicita datos al usuario y presenta los resultados. |
| `negocio/negocio_posts.py` | Envía las solicitudes HTTP y procesa sus respuestas. |
| `auxiliares/solicitudes.py` | Envía solicitudes HTTP controlando fallos de conexión y valida códigos 2xx. |
| `auxiliares/formatos.py` | Da formato a datos anidados (`address`, `company`) y booleanos. |
| `negocio/negocio_<recurso>.py` | Un módulo de negocio por recurso (comments, albums, photos, todos, users). |
| `presentación/presentacion_<recurso>.py` | Un módulo de presentación por recurso. |
| `presentación/validaciones.py` | Validaciones reutilizables de enteros, textos, emails, URLs, booleanos y coordenadas. |
| `main.py` | Inicia la aplicación. |

### Datos de una publicación

El recurso `posts` usa estos campos:

```json
{
  "userId": 1,
  "title": "Título de la publicación",
  "body": "Contenido de la publicación"
}
```

Al crear una publicación, JSONPlaceholder devuelve además un `id` de ejemplo. Para obtener una publicación por ID, actualizarla o eliminarla se usa la ruta `/posts/{id}`.

### Respuestas HTTP

Una respuesta se considera exitosa si su código pertenece al rango 2xx:

```python
200 <= respuesta.status_code < 300
```

Por ejemplo, GET y PUT suelen responder `200`, mientras que POST suele responder `201`. JSONPlaceholder es una API de demostración: POST, PUT y DELETE devuelven respuestas de ejemplo, pero los cambios no quedan guardados permanentemente.

<div style="page-break-after: always;"></div>

---

## Recursos que UDs deben implementar

Cada grupo debe contar con un flujo equivalente al de `posts`: GET para consultar todos los objetos, GET por ID para consultar uno, POST para crear, PUT para actualizar y DELETE para eliminar. Usen la URL correspondiente de `auxiliares/urls.py` y ajusten los datos solicitados y mostrados al formato de cada recurso.

| Grupo | URL | Campos principales |
| --- | --- | --- |
| `comments` | [`/comments`](https://jsonplaceholder.typicode.com/comments) | `postId`, `id`, `name`, `email`, `body` |
| `albums` | [`/albums`](https://jsonplaceholder.typicode.com/albums) | `userId`, `id`, `title` |
| `photos` | [`/photos`](https://jsonplaceholder.typicode.com/photos) | `albumId`, `id`, `title`, `url`, `thumbnailUrl` |
| `todos` | [`/todos`](https://jsonplaceholder.typicode.com/todos) | `userId`, `id`, `title`, `completed` |
| `users` | [`/users`](https://jsonplaceholder.typicode.com/users) | `id`, `name`, `username`, `email`, `address`, `phone`, `website`, `company` |

En `users`, los campos `address` y `company` contienen objetos anidados. En `todos`, `completed` es un valor booleano. Consideren estas diferencias al construir las solicitudes y al mostrar los resultados.

### Pasos sugeridos

1. **Revisar el recurso:** confirmar la URL y los campos de su grupo en la tabla y en la respuesta GET de JSONPlaceholder.
2. **Implementar la capa de negocio:** crear un módulo, por ejemplo `negocio/negocio_comments.py`, con funciones para GET de todos, GET por ID, POST, PUT y DELETE. Usar `requests` y validar las respuestas con el rango 2xx.
3. **Implementar la presentación:** crear el módulo correspondiente, por ejemplo `presentación/presentacion_comments.py`. Solicitar los campos requeridos, validar los IDs y mostrar las respuestas de las consultas generales y por ID.
4. **Agregar el submenú:** crear opciones GET (todos), GET por ID, POST, PUT y DELETE en `presentación/menu_api.py`, siguiendo el patrón de `menu_posts`.
5. **Conectar el grupo:** hacer que el menú principal abra el submenú correspondiente al grupo implementado.
6. **Exportar las funciones necesarias:** actualizar `negocio/__init__.py` y `presentación/__init__.py` si el proyecto las importa desde esos paquetes.
7. **Probar el flujo:** verificar GET, POST, PUT y DELETE, incluyendo entradas inválidas y códigos HTTP de éxito o error.

No dupliquen sin cambios las columnas, campos ni mensajes de `posts`: cada recurso tiene una estructura distinta.

<div style="page-break-after: always;"></div>

---

## Lista de revisión

Si desea hacer un checklist para revisar que todo esté funcionando OK, puede usar este ejemplo.

- [ ] El grupo se puede seleccionar desde el menú principal.
- [ ] El submenú ofrece GET, POST, PUT y DELETE.
- [ ] GET muestra los campos propios del recurso.
- [ ] GET por ID solicita un ID y muestra solo el objeto correspondiente.
- [ ] POST envía un cuerpo JSON con los campos requeridos.
- [ ] PUT y DELETE usan el ID del recurso en la URL.
- [ ] Los IDs y demás entradas se validan antes de enviar la solicitud.
- [ ] Se acepta cualquier respuesta HTTP 2xx como exitosa.
- [ ] Los errores de la API se informan claramente.
- [ ] Se considera que las modificaciones de JSONPlaceholder son simuladas y no persistentes.

---
