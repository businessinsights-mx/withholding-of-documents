from odoo import api, models
from odoo.fields import Domain


class ProductTemplate(models.Model):
    _inherit = "product.template"

    @api.depends_context("uid")
    def _compute_product_document_count(self):
        return super()._compute_product_document_count()

    def _get_product_document_domain(self):
        domain = super()._get_product_document_domain()
        if self.env.user.has_group(
            "withholding_of_documents.group_hide_product_documents"
        ):
            domain = Domain(domain) & Domain(
                "create_uid", "=", self.env.user.id
            )
        return domain
