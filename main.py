from pyscript import Element

def calculate_order(event):
    total = 0
    items = []

    # Check which items are selected
    if Element("carbonara").element.checked:
        total += 70
        items.append("Spaghetti Carbonara")
    if Element("garlic").element.checked:
        total += 10
        items.append("Garlic Bread")
    if Element("salad").element.checked:
        total += 65
        items.append("Caesar Salad")
    if Element("icedtea").element.checked:
        total += 10
        items.append("Iced Tea")
    if Element("sparkling").element.checked:
        total += 25
        items.append("Sparkling Water")

    # Get customer info
    name = Element("name").value
    address = Element("address").value
    contact = Element("contact").value

    # Build summary
    summary = f"""
    <strong>Order for:</strong> {name}<br>
    <strong>Address:</strong> {address}<br>
    <strong>Contact:</strong> {contact}<br>
    <strong>Items:</strong> {', '.join(items)}<br>
    <strong>Total:</strong> ₱{total}.00
    """

    Element("order-summary").element.innerHTML = summary
