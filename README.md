# Withholding of Documents

Módulo para Odoo 19 que limita los documentos mostrados desde el botón
inteligente **Documentos** de productos y variantes de producto.

## Comportamiento

- Los usuarios del grupo **Ocultar documentos** sólo ven, al abrir el botón
  desde un producto o una variante, los registros `product.document` que ellos
  mismos crearon.
- Los demás usuarios conservan el comportamiento estándar de Odoo.
- La condición se incorpora al dominio de la acción, por lo que no aparece
  como un filtro removible en la interfaz.
- El contador del botón inteligente muestra únicamente la cantidad de
  documentos propios correspondientes al producto o a la variante que el
  usuario está consultando.
- El módulo no crea reglas de registro ni modifica permisos de lectura. De este
  modo no bloquea documentos usados desde presupuestos u otros flujos.

## Instalación

1. Clonar o copiar la raíz de este repositorio dentro de `addons_path` usando
   `withholding_of_documents` como nombre de la carpeta de destino.
2. Actualizar la lista de aplicaciones.
3. Instalar **Withholding of Product Documents**.
4. Asignar el grupo **Ocultar documentos** a los usuarios correspondientes.
