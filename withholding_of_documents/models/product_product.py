from odoo import api, models
from odoo.fields import Domain


class ProductProduct(models.Model):
    _inherit = "product.product"

    @api.readonly
    def action_open_documents(self):
        action = super().action_open_documents()
        if self.env.user.has_group(
            "withholding_of_documents.group_hide_product_documents"
        ):
            action["domain"] = Domain(action.get("domain", Domain.TRUE)) & Domain(
                "create_uid", "=", self.env.user.id
            )
        return action
