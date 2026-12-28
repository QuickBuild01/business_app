import json
import os

import frappe

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

MASTER_FILES = {
	"Business Academic Year": "academic_year.json",
	"Business Address Type": "address_type.json",
	"Business Blood Group": "blood_group.json",
	"Business Class": "class.json",
	"Business Communication Preference": "communication_preference.json",
	"Business Contact Type": "contact_type.json",
	"Business Customer Category": "customer_category.json",
	"Business Customer Group": "customer_group.json",
	"Business Department": "department.json",
	"Business Designation": "designation.json",
	"Business Document Type": "document_type.json",
	"Business Employment Type": "employment_type.json",
	"Business Entity Type": "entity_type.json",
	"Business Government ID Type": "government_id_type.json",
	"Business KYC Status": "kyc_status.json",
	"Business Marital Status": "marital_status.json",
	"Business Party Type": "party_type.json",
	"Business Payment Mode": "payment_mode.json",
	"Business Qualification": "qualification.json",
	"Business Relationship Type": "relationship_type.json",
	"Business Section": "section.json",
	"Business Shift Type": "shift_type.json",
	"Business Status": "status.json",
	"Business Vendor Category": "vendor_category.json",
	"Business Vendor Group": "vendor_group.json",
}


def setup_master_data():
	for doctype, filename in MASTER_FILES.items():
		with open(os.path.join(DATA_DIR, filename)) as f:
			titles = json.load(f)

		fieldname = frappe.get_meta(doctype).title_field or "title"

		for title in titles:
			if frappe.db.exists(doctype, title):
				continue
			frappe.get_doc({"doctype": doctype, fieldname: title}).insert(ignore_permissions=True)
			print(f"[business_app setup] {doctype}: '{title}' added")

	frappe.db.commit()
