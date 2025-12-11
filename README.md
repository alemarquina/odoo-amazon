# Odoo + Amazon

Odoo Amazon es un módulo que brinda una solución Middle-ware (Intermediaria) que centraliza la gestión de ventas de Amazon dentro de Odoo

## Características principales

*  **Conexión Segura y Automática (SP-API)**: Utiliza la última tecnología de Amazon para gestionar y renovar automáticamente tus credenciales de acceso, garantizando una conexión estable y segura sin intervenciones manuales.
*  **Gestión Centralizada Multicuenta**: Controla todas las tiendas y mercados internacionales (EE.UU., MX, etc.) desde un único panel en Odoo, identificando automáticamente el origen de cada operación.
*  **Automatización de Pedidos**: Sincroniza automáticamente las órdenes de venta desde Amazon hacia Odoo, clasificándolas visualmente por su logística (FBA o FBM) y estado para eliminar la carga manual de datos.
*  **Sincronización de Productos**: Visualiza datos clave como ASIN, precios y estado del inventario directamente en la ficha de Odoo, protegiendo la información crítica contra modificaciones accidentales.

## Tecnologías utilizadas

<div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 10px;">

  [![Odoo](https://img.shields.io/badge/Odoo-714B67?style=for-the-badge&logo=odoo&logoColor=white)](https://www.odoo.com/)
  [![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
  [![XML](https://img.shields.io/badge/XML-orange?style=for-the-badge&logo=xml&logoColor=white)](https://www.w3.org/XML/)
  [![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
  [![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)](https://git-scm.com/)

</div>

## Estructura de carpetas

```
odoo-amazon/
├── data/
├── models/
├── security/
├── static/
│   └── description/
├── views/
├── wizard/
├── __init__.py
└── __manifest__.py
```

* Software Company: **Digilab**