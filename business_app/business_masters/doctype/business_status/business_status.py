# Copyright (c) 2026, sk and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document

# Business Party's "status" field defaults to this exact value (see business_party.json).
# Renaming or deleting it would silently break that default with no error.
PROTECTED_STATUSES = {"Active"}


class BusinessStatus(Document):
	def before_rename(self, old, new, merge=False):
		if old in PROTECTED_STATUSES:
			frappe.throw(
				_("{0} is relied on as Business Party's default status and cannot be renamed.").format(old)
			)

	def on_trash(self):
		if self.name in PROTECTED_STATUSES:
			frappe.throw(
				_("{0} is relied on as Business Party's default status and cannot be deleted.").format(self.name)
			)
