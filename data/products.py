def get_products():
    """
    Standardized Knowledge Base. 
    Includes specific data for all three POC Test Cases.
    """
    return [
        # --- TEST CASE 1: ORDER STATUS ---
        {
            "id": "SUP_001",
            "category": "Support",
            "content": "Order Tracking: Check status in 'My Orders'. 'Processing' means packing; 'Shipped' means the order is with the carrier."
        },
        # --- TEST CASE 2: RETURN POLICY ---
        {
            "id": "POL_001",
            "category": "Policy",
            "content": "Return Policy: Electronics have a 15-day return window. Standard items have a 30-day window. Items must be in original packaging."
        },
        # --- TEST CASE 3: ZEPHYR-X SPECS ---
        {
            "id": "P2001",
            "category": "Electronics",
            "content": "Product: Zephyr-X Laptop. Specs: 15.6-inch OLED display, 16GB RAM, 1TB SSD. Battery life: 12 hours. Brand: Zephyr. Stock: In Stock."
        }
    ]