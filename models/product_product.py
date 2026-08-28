from odoo import api, models


class ProductProduct(models.Model):
    _inherit = "product.product"

    @api.depends_context("uid")
    def _compute_product_document_count(self):
        if not self.env.user.has_group(
            "withholding_of_documents.group_hide_product_documents"
        ):
            return super()._compute_product_document_count()

        for product in self:
            product.product_document_count = self.env[
                "product.document"
            ].search_count([
                ("res_model", "=", "product.product"),
                ("res_id", "=", product.id),
                ("create_uid", "=", self.env.user.id),
            ])
