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

## Estructura

La raíz de este repositorio contiene directamente el addon. Al copiarlo,
clonarlo o agregarlo como submódulo dentro de un repositorio principal de
Odoo.sh, la carpeta de destino debe llamarse `withholding_of_documents`.

## Instalación

1. Incorporar este repositorio al código de Odoo.sh dentro de una carpeta
   llamada `withholding_of_documents`.
2. Esperar a que termine el nuevo build.
3. Instalar o actualizar **Withholding of Product Documents** desde
   Aplicaciones.
4. Asignar el grupo **Ocultar documentos** a los usuarios correspondientes.

En una instalación tradicional, clonar la raíz del repositorio como
`withholding_of_documents` dentro de una ruta incluida en `addons_path` y
actualizar la lista de aplicaciones.
