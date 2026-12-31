import frappe


def ensure_slallp_customizations():
	"""Ensure Book Custom Fields, Naming Series Property Setters, and Operations sidebar entry exist."""
	custom_fields = [
		{
			"dt": "Book",
			"fieldname": "book_subject",
			"label": "Book Subject",
			"fieldtype": "Link",
			"options": "Book Subject",
			"insert_after": "book_type_abbr",
			"in_standard_filter": 1,
		},
		{
			"dt": "Book",
			"fieldname": "book_subject_abbr",
			"label": "Book Subject Abbr",
			"fieldtype": "Data",
			"fetch_from": "book_subject.subject_abbr",
			"read_only": 1,
			"insert_after": "book_subject",
		},
		{
			"dt": "Book",
			"fieldname": "bare_act_letter",
			"label": "Bare Act Letter",
			"fieldtype": "Data",
			"read_only": 1,
			"hidden": 1,
			"insert_after": "book_subject_abbr",
		},
	]
	for cf in custom_fields:
		name = f"{cf['dt']}-{cf['fieldname']}"
		if not frappe.db.exists("Custom Field", name):
			frappe.get_doc({"doctype": "Custom Field", **cf}).insert(ignore_permissions=True)

	property_setters = [
		("Asset", "naming_series", "options", "ACC-AST-.YYYY.-", "Text"),
		("Asset", "naming_series", "default", "ACC-AST-.YYYY.-", "Text"),
		("Book", "naming_series", "options", "BA-.bare_act_letter.-.##\nB-.book_subject_abbr.-.##", "Text"),
		("Book", "naming_series", "default", "B-.book_subject_abbr.-.##", "Text"),
		("Book", "naming_series", "hidden", "0", "Check"),
		("Matter", "naming_series", "options", ".branch..YY..MM..###..file_type_abbr._.service_abbr", "Text"),
		("Matter", "naming_series", "default", ".branch..YY..MM..###..file_type_abbr._.service_abbr", "Text"),
	]
	for dt, fn, prop, val, ptype in property_setters:
		ps_name = f"{dt}-{fn}-{prop}"
		if frappe.db.exists("Property Setter", ps_name):
			frappe.db.set_value("Property Setter", ps_name, "value", val)
		else:
			frappe.make_property_setter({
				"doctype": dt,
				"fieldname": fn,
				"property": prop,
				"value": val,
				"property_type": ptype,
			})

	# Remove Book Subject from Operations Sidebar if present
	if frappe.db.exists("Sidebar", "Operations"):
		ops_sb = frappe.get_doc("Sidebar", "Operations")
		orig_len = len(ops_sb.items)
		ops_sb.items = [it for it in ops_sb.items if it.link_to != "Book Subject"]
		if len(ops_sb.items) != orig_len:
			ops_sb.save(ignore_permissions=True)

	# Add Book Subject to Law Library Sidebar if present
	if frappe.db.exists("Sidebar", "Law Library"):
		lib_sb = frappe.get_doc("Sidebar", "Law Library")
		if not any(it.link_to == "Book Subject" for it in lib_sb.items):
			lib_sb.append("items", {
				"label": "Book Subject",
				"link_to": "Book Subject",
				"link_type": "DocType",
				"type": "Link",
				"icon": "book",
				"collapsible": 1,
			})
			lib_sb.save(ignore_permissions=True)

	frappe.db.commit()
	frappe.clear_cache()
