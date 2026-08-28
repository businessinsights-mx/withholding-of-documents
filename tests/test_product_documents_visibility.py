import base64

from odoo import Command
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestProductDocumentsVisibility(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.restricted_user = cls.env["res.users"].create({
            "name": "Restricted Product Document User",
            "login": "restricted_product_document_user",
            "group_ids": [
                Command.link(cls.env.ref("base.group_user").id),
                Command.link(
                    cls.env.ref(
                        "withholding_of_documents.group_hide_product_documents"
                    ).id
                ),
            ],
        })
        cls.regular_user = cls.env["res.users"].create({
            "name": "Regular Product Document User",
            "login": "regular_product_document_user",
            "group_ids": [Command.link(cls.env.ref("base.group_user").id)],
        })
        cls.product = cls.env["product.product"].create({"name": "Test Product"})
        cls.restricted_document = cls._create_product_document(
            cls.restricted_user, "Restricted user document"
        )
        cls.regular_document = cls._create_product_document(
            cls.regular_user, "Regular user document"
        )

    @classmethod
    def _create_product_document(cls, user, name):
        attachment = cls.env["ir.attachment"].with_user(user).sudo().with_context(
            no_document=True,
            disable_product_documents_creation=True,
        ).create({
            "name": name,
            "datas": base64.b64encode(name.encode()),
            "mimetype": "text/plain",
            "res_model": "product.product",
            "res_id": cls.product.id,
        })
        return cls.env["product.document"].with_user(user).sudo().create({
            "ir_attachment_id": attachment.id,
        })

    def _documents_from_action(self, user):
        action = self.product.with_user(user).action_open_documents()
        return self.env["product.document"].sudo().search(action["domain"])

    def test_group_user_only_sees_documents_they_created_from_action(self):
        documents = self._documents_from_action(self.restricted_user)

        self.assertEqual(documents, self.restricted_document)

    def test_regular_user_keeps_standard_action_domain(self):
        documents = self._documents_from_action(self.regular_user)

        self.assertEqual(
            set(documents.ids),
            set((self.restricted_document + self.regular_document).ids),
        )

    def test_group_does_not_restrict_direct_read_access(self):
        self.regular_document.with_user(self.restricted_user).check_access("read")
        self.assertEqual(
            self.regular_document.with_user(self.restricted_user).name,
            "Regular user document",
        )
