from import shop_tools shop_tools.subtotal, shop_tools.add_vat, shop_tools.discount

momo = shop_tools.subtotal(150, 2)
Discount = shop_tools.discount(momo)
total = shop_tools.add_vat(Discount)
print(f"Momo: Rs. {momo}")
print(f"Discount: Rs. {Discount}")
print(f"With VAT: Rs. {total}")