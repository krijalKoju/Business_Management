import frappe

@frappe.whitelist(allow_guest=True)
def my_api():
    # Your custom logic here
    data = frappe.frappe.db.get_all('Vendor', 
    fields={"Name","Address","Number","Gender","type_of_goods"})
    return data

@frappe.whitelist(allow_guest=True)
def insert_api():
    doc = frappe.get_doc({
    "doctype": "Vendor",
    "name1": "John Traders",
    "address": "Kathmandu",
    "number": "9812345678",
    "gender": "Male",
    "type_of_goods": "Electronics"
    })
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    return {"message": "Vendor added successfully!"}


@frappe.whitelist(allow_guest=True)
def delete_api():
    frappe.db.delete("Vendor", {
        "name1": "Aayush" 
    })
    return "Vendor deleted"


@frappe.whitelist(allow_guest=True)
def update_api():
    frappe.db.set_value('Vendor', '2', {
    'name1': 'New Subject',
    'address': 'Dolpa',
    'type_of_goods': 'Pharmaceuticals'
    })
    return "Vendor Data Edited"



# For authenticated user

@frappe.whitelist()  # 👈 remove allow_guest=True
def my_auth_api():
    # Only authenticated users can reach here
    data = frappe.db.get_all(
        'Vendor',
        fields=["Name", "Address", "Number", "Gender", "type_of_goods"]
    )
    return data


@frappe.whitelist()
def insert_auth_api():
    doc = frappe.get_doc({
    "doctype": "Vendor",
    "name1": "ABCD",
    "address": "Kathmandu",
    "number": "9812345678",
    "gender": "Male",
    "type_of_goods": "Electronics"
    })
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    return {"message": "Vendor added successfully!"}


@frappe.whitelist()
def delete_auth_api():
    frappe.db.delete("Vendor", {
        "name1": "ABCD" 
    })
    return "Vendor deleted"


@frappe.whitelist()
def update_auth_api():
    frappe.db.set_value('Vendor', '2', {
    'name1': 'New ',
    'address': 'Dolpa',
    'type_of_goods': 'Pharmaceuticals'
    })
    return "Vendor Data Edited"






@frappe.whitelist()
def my_auth_order(name):
    # Only authenticated users can reach here
    data = frappe.db.get_all(
        'Orders',
        filters={"vendor_name":name},
        fields=["vendor_name", "pending_pickups", "cancelled_orders", "high_value_orders", "delayed_orders", "completed_orders"]
    )
    return data


@frappe.whitelist()
def orders_status(name):
    sql_query = """SELECT v.name1, o.pending_pickups, o.cancelled_orders, o.high_value_orders, o.delayed_orders """ \
                  """FROM tabVendor v JOIN tabOrders o ON v.name = o.vendor_name WHERE v.name = %s ;"""
    return frappe.db.sql(sql_query,(name,),as_dict=True)