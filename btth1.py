cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    try:
        choice = int(input("""
===== AMAZON CART MANAGEMENT SYSTEM =====
1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
Chọn chức năng: """))

        match choice:

            case 1:
                if not cart_items:
                    print("Giỏ hàng đang trống")
                else:
                    total_quantity = 0
                    total_money = 0

                    print("\nCHI TIẾT GIỎ HÀNG")

                    for i, product in enumerate(cart_items, 1):
                        thanh_tien = product["number"] * product["price"]

                        print(
                            f"{i}. {product['id']} | "
                            f"{product['name']} | "
                            f"SL: {product['number']} | "
                            f"Đơn giá: {product['price']:,} | "
                            f"Thành tiền: {thanh_tien:,}"
                        )

                        total_quantity += product["number"]
                        total_money += thanh_tien

                    print(f"\nTổng số lượng sản phẩm: {total_quantity}")
                    print(f"Tổng tiền: {total_money:,} VNĐ")

            case 2:
                product_id = input("Nhập mã sản phẩm: ").strip().upper()
                found = False

                for product in cart_items:
                    if product["id"] == product_id:
                        found = True

                        while True:
                            try:
                                quantity = int(input("Nhập số lượng thêm: "))
                                if quantity <= 0:
                                    print("Số lượng phải lớn hơn 0")
                                else:
                                    break
                            except ValueError:
                                print("Dữ liệu không hợp lệ")

                        product["number"] += quantity
                        print("Đã cộng dồn số lượng")
                        break

                if not found:
                    product_name = input("Nhập tên sản phẩm: ")

                    while True:
                        try:
                            quantity = int(input("Nhập số lượng: "))
                            if quantity <= 0:
                                print("Số lượng phải lớn hơn 0")
                            else:
                                break
                        except ValueError:
                            print("Dữ liệu không hợp lệ")

                    while True:
                        try:
                            price = int(input("Nhập đơn giá: "))
                            if price < 0:
                                print("Đơn giá không được âm")
                            else:
                                break
                        except ValueError:
                            print("Dữ liệu không hợp lệ")

                    cart_items.append({
                        "id": product_id,
                        "name": product_name,
                        "number": quantity,
                        "price": price
                    })

                    print("Thêm sản phẩm thành công")

            case 3:
                product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

                found = False

                for product in cart_items:
                    if product["id"] == product_id:
                        found = True

                        while True:
                            try:
                                new_quantity = int(input("Nhập số lượng mới: "))
                                if new_quantity <= 0:
                                    print("Số lượng phải lớn hơn 0")
                                else:
                                    break
                            except ValueError:
                                print("Dữ liệu không hợp lệ")

                        product["number"] = new_quantity
                        print("Cập nhật thành công")
                        break

                if not found:
                    print("Mã sản phẩm không tồn tại trong giỏ hàng")

            case 4:
                product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

                found = False

                for product in cart_items:
                    if product["id"] == product_id:
                        cart_items.remove(product)
                        found = True
                        print("Xóa sản phẩm thành công")
                        break

                if not found:
                    print("Mã sản phẩm không tồn tại trong giỏ hàng")

            case 5:
                print("Thoát chương trình")
                break

            case _:
                print("Lựa chọn không hợp lệ")

    except ValueError:
        print("Vui lòng nhập số từ 1-5")