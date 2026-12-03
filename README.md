# Cálculo de subtotal

## Requisitos
Docker Desktop con Docker Compose.

## Ejecución
Desde la carpeta del proyecto ejecutar:

    docker compose up --build -d
    docker compose ps

## Prueba Navegador

Abrir en el navegador:

http://localhost:5000/pedido?cantidad=5&precio=2

## Comunicación
Entrada recibe la cantidad y el precio por HTTP y envía los datos a procesador mediante POST. Procesador multiplica los valores y devuelve el subtotal. Entrada devuelve el resultado al cliente.

## Detener

    docker compose down
