frappe.pages['vendor-management'].on_page_load = function(wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Vendor Data',
		single_column: true
	});


	page.set_title('My Page')

	page.set_indicator('Done', 'green')

	let $btn = page.set_primary_action ('New', ()=>frappe.msgprint("Click New"), 'octicon octicon-plus')

	let $btnOne = page.set_secondary_action ('Refresh', ()=>frappe.msgprint("Click Refresh"), 'octicon octicon-plus')

	page.add_menu_item('Send Email', ()=> frappe.msgprint("Click Send Email"))

	page.add_action_item('Delete', ()=> frappe.msgprint("Cliced Delect"))

	// let field = page.add_field({
	// 	label: 'Status',
	// 	field: 'Select',
	// 	fieldname: 'status',
	// 	Options: [
	// 		'Open',
	// 		'Closed',
	// 		'Cancelled'
	// 	],
	// 	change() {
	// 		frappe.msgprint(field.get_value());
	// 	}
	// });
}



