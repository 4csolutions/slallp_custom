# Copyright (c) 2026, 4C Solutions and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class BookSubject(Document):
	def validate(self):
		if not self.subject_abbr and self.subject_name:
			for ch in self.subject_name.strip():
				if ch.isalnum():
					self.subject_abbr = ch.upper()
					break
