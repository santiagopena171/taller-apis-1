# Taller de APIs — Resumen y Ejemplo

Este repositorio contiene:

- Un resumen práctico sobre qué es una API, por qué se usa, tipos comunes (REST/GraphQL/SOAP) y buenas prácticas clave, basado en el artículo de Red Hat.
- Un ejemplo mínimo en Python que consulta una API pública (PokéAPI) y muestra información de un Pokémon. Incluye modo offline con una respuesta de ejemplo para poder probar sin conexión.

## 1) Resumen del tema “¿Qué es una API?”

- Definición: Una API (Application Programming Interface) es un contrato que permite que dos aplicaciones se comuniquen mediante reglas claras (endpoints, métodos, formatos de datos y códigos de respuesta).
- Beneficios:
  - Reutilización y composición: exponer capacidades sin revelar la implementación.
  - Integración: conectar servicios internos/externos con bajo acoplamiento.
  - Escalabilidad: habilita arquitecturas modulares, microservicios y evolución independiente.
- Conceptos básicos:
  - Endpoints: URLs que representan recursos o acciones.
  - Métodos: típicamente HTTP (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`).
  - Representaciones: formatos de datos como JSON o XML.
  - Estado y códigos: respuestas con `2xx` (éxito), `4xx` (error del cliente), `5xx` (error del servidor).
  - Versionado: gestionar cambios sin romper clientes (p. ej. `v1`, `v2`).
- Estilos y tipos:
  - REST: orientado a recursos, usa HTTP y JSON con semántica sencilla.
  - GraphQL: consulta declarativa, el cliente pide exactamente los campos que necesita.
  - SOAP: protocolo más estricto basado en XML, común en entornos empresariales legados.
- Seguridad y control:
  - Autenticación/Autorización: API keys, OAuth 2.0, JWT.
  - Gobernanza: límites de tasa (rate limiting), cuotas, auditoría y monitoreo.
  - API Gateway: punto de entrada que aplica políticas, enruta, cachea y observa.
- Buenas prácticas:
  - Documentación clara (OpenAPI/Swagger), ejemplos y códigos de error consistentes.
  - Idempotencia donde aplica; uso correcto de status HTTP.
  - Paginación, filtros y ordenamiento para eficiencia.
  - Observabilidad: métricas, logs correlacionados y trazas distribuidas.

## 2) Ejemplo: consumir una API pública

- API elegida: PokéAPI (no requiere autenticación).
- Endpoint de ejemplo: `https://pokeapi.co/api/v2/pokemon/{id|name}`
- Archivo: `src/poke_client.py`
  - Obtiene un Pokémon por nombre o id.
  - Muestra nombre, id, altura, peso, habilidades y tipos.
  - Modo offline: usa `samples/pokemon_bulbasaur.json` para probar sin internet.

### Requisitos

- Python 3.8+ (usa solo la biblioteca estándar, no necesita paquetes extra).

### Cómo ejecutar

1) Desde el navegador (recomendado para la entrega):

- Abre `index.html` y usa la demo interactiva. Incluye resumen del tema y conexión a PokéAPI (con modo offline de respaldo).

2) Online por consola (opcional):

```
python src/poke_client.py --name bulbasaur
python src/poke_client.py --id 25
```

3) Offline (sin internet, usando la muestra incluida):

```
python src/poke_client.py --offline samples/pokemon_bulbasaur.json
```

4) Guardar la respuesta cruda en un archivo:

```
python src/poke_client.py --name pikachu --save samples/last_response.json
```

Salidas esperadas: resumen con los datos principales y, opcionalmente, un archivo JSON con la respuesta completa.

## 3) Subir a GitHub

Si es la primera vez en esta carpeta:

```
git init
git add .
git commit -m "Taller APIs: resumen y ejemplo"
git branch -M main
```

En GitHub crea un repositorio vacío y luego:

```
git remote add origin https://github.com/<tu-usuario>/<tu-repo>.git
git push -u origin main
```

Listo. Comparte el link del repositorio y este README como resumen de la consigna.
