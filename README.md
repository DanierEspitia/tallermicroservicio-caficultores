# Microservicio de Liquidación de Pago para Recolectores de Café

## Descripción

API REST desarrollada con FastAPI para calcular el pago semanal de los recolectores de café de una cooperativa.

La API recibe:

* Nombre del recolector.
* Kilos recolectados durante los seis días hábiles de la semana.

La aplicación calcula:

* Total de kilos recolectados.
* Pago base ($600 COP por kilo).
* Bono según la cantidad recolectada.
* Pago total.

## Ejecutar localmente

```bash
uvicorn main:app --reload
```

## Construir la imagen Docker

```bash
docker build -t microservicio-cafe .
```

## Ejecutar el contenedor

```bash
docker run -p 9050:8000 microservicio-cafe
```

## Documentación de la API

Local:

```text
http://localhost:8000/docs
```

Docker:

```text
http://localhost:9050/docs
```
