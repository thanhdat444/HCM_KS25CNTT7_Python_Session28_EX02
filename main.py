class DeliveryOrder():
    def __init__(self, order_id, receiver_name, base_fee, distance, surcharge):
        self.order_id = order_id
        self.receiver_name = receiver_name
        self.base_fee = base_fee
        self.distance = distance
        self.surcharge = surcharge
        self.total_delivery_cost = 0
        self.delivery_status = None

        self.calculate_total_cost()
        self.classify_delivery_status()

    def calculate_total_cost(self):
        self.total_delivery_cost = (self.base_fee *  self.distance) + self.surcharge

    def classify_delivery_status(self):
        if self.total_delivery_cost < 100000:
            self.delivery_status = "Đơn hàng Tiêu chuẩn"

        elif self.total_delivery_cost < 300000:
            self.delivery_status = "Đơn hàng Cận tỉnh"

        elif self.total_delivery_cost < 600000:
            self.delivery_status = "Đơn hàng Đường dài"

        else:
            self.delivery_status = "Đơn hàng Đặc biệt"

class OrderManager:
    def __init__(self):
        self.orders: list[DeliveryOrder] = []

    def add_order(self):
        print("---------------- THÊM VẬN ĐƠN ----------------")
        while True:
            order_id = input("Nhập mã vận đơn: ").strip().upper()

            if (order_id == ""):
                print("\nMã vận đơn không được để trống!!!!")
                continue

            found = False

            for order in self.orders:
                if (order.order_id == order_id):
                    found = True
                    print("\nMã vận đơn đã bị trùng!!!")
                    break

            if (not found):
                break

        while True:
            receiver_name = input("Nhập tên người nhận: ").strip().title()

            if (receiver_name):
                break

            print("\nTên người nhận không được để trống!!!")

        while True:
            try:
                base_fee = int(input("Nhập cước nền: "))

                if (base_fee <= 0):
                    print("\nCước nền phải lớn hơn 0")
                    continue

                break

            except ValueError:
                print("\nCước nền phải là số nguyên dương!!!")
        
        while True:
            try:
                distance = int(input("Nhập khoảng cách (km): "))

                if not (1 <= distance <= 5000):
                    print("\nKhoảng cách phải nằm trong khoảng (1 -> 5000) km")
                    continue

                break

            except ValueError:
                print("\nKhoảng cách phải là số nguyên dương!!!")

        while True:
            try:
                surcharge = int(input("Nhập phụ phí: "))

                if (surcharge <= 0):
                    print("\nPhụ phí phải lớn hơn 0")
                    continue

                break

            except ValueError:
                print("\nPhụ phí phải là số nguyên dương!!!")

        new_order = DeliveryOrder(
            order_id,
            receiver_name,
            base_fee,
            distance,
            surcharge
        )

        self.orders.append(new_order)

        print("\nĐã thêm vân đơn thành công!!!")

        

    def show_all_orders(self):
        if (not self.orders):
            print("\nHệ thống chưa có vận đơn nào")
            return
        
        print("---------------- DANH SÁCH VẬN ĐƠN ----------------")
        print(f"{"Mã Đơn":<6} | {"Tên người nhận":<20} | {"Cước nền":<9} | {"Khoảng cách (km)":<16} | {"Phụ phí":<9} | {"Tổng chi phí":<12} | {"Trạng thái đơn"}")
        print("-" * 102)

        for order in self.orders:
            print(
                f"{order.order_id:<6} | "
                f"{order.receiver_name:<20} | "
                f"{order.base_fee:<9,} | "
                f"{order.distance:<16} | "
                f"{order.surcharge:<9,} | "
                f"{order.total_delivery_cost:<12,} | "
                f"{order.delivery_status}"
            )

    def update_order(self):
        if (not self.orders):
            print("\nHệ thống chưa có vận đơn nào")
            return
        
        print("---------------- CẬP NHẬT VẬN ĐƠN ----------------")

        while True:
            search_id_update = input("Nhập mã vận đơn cần cập nhật: ").strip().upper()

            if (search_id_update):
                break

            print("\nMã vận đơn không được để trống!!!")

        found = False

        for order in self.orders:
            if (order.order_id == search_id_update):
                found = True

                while True:
                    try:
                        new_base_fee = int(input("Nhập cước nền: "))

                        if (new_base_fee <= 0):
                            print("\nCước nền phải lớn hơn 0")
                            continue

                        break

                    except ValueError:
                        print("\nCước nền phải là số nguyên dương!!!")
                
                while True:
                    try:
                        new_distance = int(input("Nhập khoảng cách (km): "))

                        if not (1 <= new_distance <= 5000):
                            print("\nKhoảng cách phải nằm trong khoảng (1 -> 5000) km")
                            continue

                        break

                    except ValueError:
                        print("\nKhoảng cách phải là số nguyên dương!!!")

                while True:
                    try:
                        new_surcharge = int(input("Nhập phụ phí: "))

                        if (new_surcharge <= 0):
                            print("\nPhụ phí phải lớn hơn 0")
                            continue

                        break

                    except ValueError:
                        print("\nPhụ phí phải là số nguyên dương!!!")

                order.base_fee = new_base_fee
                order.distance = new_distance
                order.surcharge = new_surcharge

                order.calculate_total_cost()
                order.classify_delivery_status()

                print("\nĐã cập nhật thành công!!!")

                break

        if (not found):
            print(f"\nKhông tìm thấy mã vận đơn {search_id_update}")

    def delete_order(self):
        if (not self.orders):
            print("\nHệ thống chưa có vận đơn nào")
            return
        
        print("---------------- XÓA VẬN ĐƠN ----------------\n")

        while True:
            search_id_delete = input("Nhập mã vận đơn cần xóa: ").strip().upper()

            if (search_id_delete):
                break

            print("\nMã vận đơn không được để trống!!!")

        found = False

        for order in self.orders:
            if (order.order_id == search_id_delete):
                found = True

                confirm = input("Bạn có chắc muốn xóa vận đơn này khỏi hệ thống không? (Y/N): ").strip().lower()

                match confirm:
                    case "y":
                        self.orders.remove(order)
                        print("\nĐã xóa vận đơn thành công!!!")
                        return
                    case "n":
                        print("\nĐã xác nhận không xóa vận đơn!!!")
                        return
                    case _:
                        print("Lỗi: Lựa chọn không hợp lệ!!!")
                        return
                    
        if (not found):
            print(f"\nKhông tìm thấy mã vận đơn {search_id_delete}")

    def search_by_receiver(self):
        if (not self.orders):
            print("\nHệ thống chưa có vận đơn nào")
            return
        
        print("---------------- XÓA VẬN ĐƠN ----------------\n")

        while True:
            search_name = input("Nhập tên người nhận: ").strip().upper()

            if (search_name):
                break

            print("\nMã vận đơn không được để trống!!!")

        found = False
        find_order = []

        for order in self.orders:
            if (search_name in order.receiver_name.upper()):
                found = True
                find_order.append(order)

        if (found):
            print("---------------- DANH SÁCH VẬN ĐƠN ----------------")
            print(f"{"Mã Đơn":<6} | {"Tên người nhận":<20} | {"Cước nền":<9} | {"Khoảng cách (km)":<16} | {"Phụ phí":<9} | {"Tổng chi phí":<12} | {"Trạng thái đơn"}")
            print("-" * 102)

            for order in find_order:
                print(
                    f"{order.order_id:<6} | "
                    f"{order.receiver_name:<20} | "
                    f"{order.base_fee:<9,} | "
                    f"{order.distance:<16} | "
                    f"{order.surcharge:<9,} | "
                    f"{order.total_delivery_cost:<12,} | "
                    f"{order.delivery_status}"
                )
        else:
            print(f"\nKhông tìm thấy vận đơn có tên: {search_name}")
                


def menu():
    print("""
================ MENU ================
1. Hiển thị danh sách vận đơn trong hệ thống
2. Nhập vận đơn mới
3. Cập nhật thông tin vận đơn
4. Xóa vận đơn khỏi hệ thống
5. Tìm kiếm vận đơn theo tên người nhận
6. Thoát
=====================================""")
    
def main():

    order = OrderManager()

    while True:
        menu()

        choice = input("Nhập lựa chọn của bạn (1-6): ").strip()

        match choice:
            case "1":
                order.show_all_orders()
            case "2":
                order.add_order()
            case "3":
                order.update_order()
            case "4":
                order.delete_order()
            case "5":
                order.search_by_receiver()
            case "6":
                print("\nCảm ơn bạn đã sử dụng hệ thống quản lý vận đơn!\n")
                break
            case _:
                print("\nLỗi: Lựa chọn của bạn không hợp lệ!!!\n")

if __name__ == "__main__":
    main()