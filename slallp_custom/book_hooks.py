import re
import frappe
from frappe import _


def extract_bare_act_letter(title: str) -> str:
	"""Return the first letter of a Bare Act title, ignoring a leading 'The '."""
	cleaned = (title or "").strip()
	cleaned = re.sub(r"^the\s+", "", cleaned, flags=re.IGNORECASE).strip()
	for ch in cleaned:
		if ch.isalnum():
			return ch.upper()
	return "X"


def prepare_book_naming(doc, method=None):
	"""Populate Book Subject abbreviation and Bare Act letter before autoname runs."""
	if doc.get("book_subject"):
		abbr = frappe.db.get_value("Book Subject", doc.book_subject, "subject_abbr")
		if not abbr:
			abbr = doc.book_subject.strip()[0].upper()
		doc.book_subject_abbr = abbr

	if doc.get("naming_series") == "B-.book_subject_abbr.-.##" and not doc.get("book_subject_abbr"):
		frappe.throw(_("Please select a Book Subject to generate the Book ID."))

	doc.bare_act_letter = extract_bare_act_letter(doc.get("book_title") or "")
