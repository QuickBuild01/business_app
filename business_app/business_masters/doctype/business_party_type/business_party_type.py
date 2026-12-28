# Copyright (c) 2026, sk and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document

# Business Party's tab depends_on rules and the linked-student/guardian link_filters
# match on these exact names (see business_party.json, business_party_linked_student.json,
# business_party_student_guardian.json). Renaming or deleting any of them would silently
# break that tab visibility / filtering with no error.
PROTECTED_PARTY_TYPES = {"Customer", "Vendor", "Employee", "Student", "Parent"}


class BusinessPartyType(Document):
	def before_rename(self, old, new, merge=False):
		if old in PROTECTED_PARTY_TYPES:
			frappe.throw(
				_("{0} is relied on by Business Party's tab visibility and link filters and cannot be renamed.").format(old)
			)

	def on_trash(self):
		if self.name in PROTECTED_PARTY_TYPES:
			frappe.throw(
				_("{0} is relied on by Business Party's tab visibility and link filters and cannot be deleted.").format(self.name)
			)
