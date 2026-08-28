# withholding-of-documents
Modify the action_open_documents method for product.product so that users belonging to a specific security group can only see the product.document records they created themselves.  Users who belong to the group should have the document list filtered by: [('create_uid', '=', self.env.user.id)]
