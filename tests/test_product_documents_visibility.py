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
        cls.restricted_viewer = cls.env["res.users"].create({
            "name": "Restricted Product Document Viewer",
            "login": "restricted_product_document_viewer",
            "group_ids": [
                Command.link(cls.env.ref("base.group_user").id),
                Command.link(
                    cls.env.ref(
                        "withholding_of_documents.group_hide_product_documents"
                    ).id
                ),
            ],
        })
        cls.product_template = cls.env["product.template"].create({
            "name": "Test Product",
        })
        cls.product = cls.product_template.product_variant_id
        cls.restricted_variant_document = cls._create_product_document(
            cls.restricted_user,
            cls.product,
            "Restricted user variant document",
        )
        cls.regular_variant_document = cls._create_product_document(
            cls.regular_user,
            cls.product,
            "Regular user variant document",
        )
        cls.restricted_template_document = cls._create_product_document(
            cls.restricted_user,
            cls.product_template,
            "Restricted user template document",
        )
        cls.regular_template_document = cls._create_product_document(
            cls.regular_user,
            cls.product_template,
            "Regular user template document",
        )
        cls.viewer_template_document = cls._create_product_document(
            cls.restricted_viewer,
            cls.product_template,
            "Restricted viewer template document",
        )
        cls.all_documents = (
            cls.restricted_variant_document
            + cls.regular_variant_document
            + cls.restricted_template_document
            + cls.regular_template_document
            + cls.viewer_template_document
        )
        cls.restricted_documents = (
            cls.restricted_variant_document
            + cls.restricted_template_document
        )

    @classmethod
    def _create_product_document(cls, user, record, name):
        attachment = cls.env["ir.attachment"].with_user(user).sudo().with_context(
            no_document=True,
            disable_product_documents_creation=True,
        ).create({
            "name": name,
            "datas": base64.b64encode(name.encode()),
            "mimetype": "text/plain",
            "res_model": record._name,
            "res_id": record.id,
        })
        return cls.env["product.document"].with_user(user).sudo().create({
            "ir_attachment_id": attachment.id,
        })

    def _documents_from_action(self, record, user):
        action = record.with_user(user).action_open_documents()
        return self.env["product.document"].sudo().search(action["domain"])

    def _document_count(self, record, user):
        record = record.with_user(user)
        return record.product_document_count

    def test_group_user_only_sees_own_documents_from_variant(self):
        documents = self._documents_from_action(
            self.product,
            self.restricted_user,
        )

        self.assertEqual(set(documents.ids), set(self.restricted_documents.ids))

    def test_group_user_only_sees_own_documents_from_template(self):
        documents = self._documents_from_action(
            self.product_template,
            self.restricted_user,
        )

        self.assertEqual(set(documents.ids), set(self.restricted_documents.ids))

    def test_regular_user_keeps_standard_domain_from_both_actions(self):
        for record in (self.product_template, self.product):
            documents = self._documents_from_action(record, self.regular_user)

            self.assertEqual(set(documents.ids), set(self.all_documents.ids))

    def test_template_document_does_not_inflate_variant_count(self):
        self.assertEqual(
            self._document_count(self.product_template, self.restricted_viewer),
            1,
        )
        self.assertEqual(
            self._document_count(self.product, self.restricted_viewer),
            0,
        )

    def test_group_user_count_matches_visible_documents(self):
        template_documents = self._documents_from_action(
            self.product_template,
            self.restricted_user,
        )
        variant_documents = self.env["product.document"].sudo().search([
            ("res_model", "=", "product.product"),
            ("res_id", "=", self.product.id),
            ("create_uid", "=", self.restricted_user.id),
        ])

        self.assertEqual(
            self._document_count(self.product_template, self.restricted_user),
            len(template_documents),
        )
        self.assertEqual(
            self._document_count(self.product, self.restricted_user),
            len(variant_documents),
        )

    def test_regular_user_keeps_standard_document_counts(self):
        self.assertEqual(
            self._document_count(self.product_template, self.regular_user),
            5,
        )
        self.assertEqual(
            self._document_count(self.product, self.regular_user),
            2,
        )

    def test_group_does_not_restrict_direct_read_access(self):
        document = self.regular_template_document.with_user(self.restricted_user)
        document.check_access("read")
        self.assertEqual(
            document.name,
            "Regular user template document",
        )
