# CMMS Industrial - Sistema de Gestión de Órdenes de Trabajo y Mantenimiento

Sistema de gestión para el control de mantenimiento industrial (CMMS) diseñado para plantas automatizadas. Permite el flujo completo desde el reporte de fallas de activos hasta el diagnóstico técnico y cierre de órdenes, exponiendo además una API REST perimetrada para la integración con sistemas externos (como aplicaciones móviles o SCADA).

## 🛠️ Tecnologías Utilizadas
* **Backend:** Django 6.0 (Python 3.14)
* **API REST:** Django REST Framework (DRF)
* **Base de Datos:** PostgreSQL
* **Seguridad:** Autenticación por Tokens Criptográficos
* **Frontend:** Django Templates + Bootstrap 5

## 🧬 Reglas de Negocio Implementadas
* **Integridad de Datos:** Los códigos de activos admiten ceros a la izquierda mediante tipado de texto (`CharField`).
* **Validación Perimetral (Backend):** No se permite la transición de una Orden de Trabajo al estado `CERRADA` si el técnico no ha registrado un diagnóstico detallado en los comentarios.
* **Seguridad Industrial:** Los endpoints de la API están completamente blindados bajo el protocolo `TokenAuthentication`, rechazando peticiones no autorizadas (`401 Unauthorized`).

## 🚀 Instalación y Configuración

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/TU_USUARIO/sistema_mantenimiento.git](https://github.com/fvdeiny/sistema_mantenimiento.git)
   cd sistema_mantenimiento