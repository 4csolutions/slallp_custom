// Copyright (c) 2026, 4C Solutions and contributors
// For license information, please see license.txt

frappe.ui.form.on("Book Subject", {
	refresh(frm) {
		frm._user_edited_abbr = Boolean(frm.doc.subject_abbr && !frm.is_new());
	},
	subject_name(frm) {
		if (frm._user_edited_abbr) return;
		const val = (frm.doc.subject_name || "").trim();
		const match = val.match(/[a-zA-Z0-9]/);
		frm.set_value("subject_abbr", match ? match[0].toUpperCase() : "");
	},
	subject_abbr(frm) {
		if (!frm.doc.subject_abbr) {
			frm._user_edited_abbr = false;
		} else if (frm.doc.__unsaved) {
			const val = (frm.doc.subject_name || "").trim();
			const match = val.match(/[a-zA-Z0-9]/);
			const autoAbbr = match ? match[0].toUpperCase() : "";
			if (frm.doc.subject_abbr !== autoAbbr) {
				frm._user_edited_abbr = true;
			}
		}
	},
});
