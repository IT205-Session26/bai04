from abc import ABC, abstractmethod

class Equipment(ABC):
    @abstractmethod
    def calculate_total_damage(self):
        pass

class Weapon(Equipment):
    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            return "Chỉ có thể dung hợp/so sánh giữa các trang bị!"
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            return "Chỉ có thể dung hợp/so sánh giữa các trang bị!"
        
        new_name = f"Fusion({self.name} + {other.name})"
        new_base_damage = self.base_damage + other.base_damage
        new_upgrade_level = self.upgrade_level + other.upgrade_level
        
        return Weapon(new_name, new_base_damage, new_upgrade_level)

class MagicMixin:
    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"Vũ khí phát ra ánh sáng ma thuật!")

class MagicSword(Weapon, MagicMixin):
    def __init__(self, name, base_damage, upgrade_level, magic_power):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10) + self.magic_power

def main():
    inventory = []

    while True:
        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
        print("1. Xem kho vũ khí & Sát thương tổng")
        print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
        print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
        print("4. Thẩm định vũ khí (So sánh lớn hơn)")
        print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
        print("6. Thoát game")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        match choice:
            case "1":
                print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
                if not inventory:
                    print("Kho vũ khí hiện đang trống.")
                    print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
                else:
                    print(f"{'STT':<5} | {'Tên vũ khí':<30} | {'Loại':<15} | {'Cấp':<5} | {'Sát thương tổng'}")
                    print("-" * 80)
                    for i, item in enumerate(inventory, 1):
                        print(f"{i:<5} | {item.name.title():<30} | {type(item).__name__:<15} | {item.upgrade_level:<5} | {item.calculate_total_damage()}")

            case "2":
                print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
                name = input("Nhập tên vũ khí: ").strip()
                try:
                    base_damage = int(input("Nhập sát thương gốc: "))
                    if base_damage <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                        
                    upgrade_level = int(input("Nhập cấp cường hóa: "))
                    if upgrade_level <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                        
                    new_weapon = Weapon(name, base_damage, upgrade_level)
                    inventory.append(new_weapon)
                    
                    print("\n>> Rèn vũ khí vật lý thành công!")
                    print(f"Tên vũ khí: {new_weapon.name.title()}")
                    print("Loại: Weapon")
                    print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
                    print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")
                except ValueError:
                    print("Giá trị nhập vào không hợp lệ!")

            case "3":
                print("\n--- RÈN KIẾM MA THUẬT ---")
                name = input("Nhập tên kiếm ma thuật: ").strip()
                try:
                    base_damage = int(input("Nhập sát thương gốc: "))
                    if base_damage <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                        
                    upgrade_level = int(input("Nhập cấp cường hóa: "))
                    if upgrade_level <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                        
                    magic_power = int(input("Nhập sức mạnh phép thuật: "))
                    if magic_power <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                        
                    new_magic_sword = MagicSword(name, base_damage, upgrade_level, magic_power)
                    inventory.append(new_magic_sword)
                    
                    print("\n>> Rèn kiếm ma thuật thành công!")
                    print(f"Tên vũ khí: {new_magic_sword.name.title()}")
                    print("Loại: MagicSword")
                    print(f"Cấp cường hóa: {new_magic_sword.upgrade_level}")
                    print(f"Sát thương gốc: {new_magic_sword.base_damage}")
                    print(f"Sức mạnh phép thuật: {new_magic_sword.magic_power}")
                    print(f"Sát thương tổng: {new_magic_sword.calculate_total_damage()}")
                except ValueError:
                    print("Giá trị nhập vào không hợp lệ!")

            case "4":
                print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
                if len(inventory) < 2:
                    print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
                else:
                    wp1 = inventory[0]
                    wp2 = inventory[1]
                    
                    print("Vũ khí thứ nhất:")
                    print(f"{wp1.name.title()} | Loại: {type(wp1).__name__} | Sát thương: {wp1.calculate_total_damage()}\n")
                    print("Vũ khí thứ hai:")
                    print(f"{wp2.name.title()} | Loại: {type(wp2).__name__} | Sát thương: {wp2.calculate_total_damage()}\n")
                    
                    result = wp1 > wp2
                    if isinstance(result, str):
                        print(result)
                    elif result is True:
                        print(f"Kết quả: {wp1.name.title()} mạnh hơn {wp2.name.title()}.")
                    elif wp2 > wp1 is True:
                        print(f"Kết quả: {wp2.name.title()} mạnh hơn {wp1.name.title()}.")
                    else:
                        print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")

            case "5":
                print("\n--- DUNG HỢP VŨ KHÍ ---")
                if len(inventory) < 2:
                    print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
                else:
                    wp1 = inventory[0]
                    wp2 = inventory[1]
                    
                    print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
                    print(f"Vũ khí 1: {wp1.name.title()} | Cấp: {wp1.upgrade_level} | Sát thương: {wp1.base_damage}")
                    print(f"Vũ khí 2: {wp2.name.title()} | Cấp: {wp2.upgrade_level} | Sát thương: {wp2.base_damage} ( base_damage)")
                    
                    new_fusion_weapon = wp1 + wp2
                    
                    if isinstance(new_fusion_weapon, str):
                        print(new_fusion_weapon)
                    else:
                        inventory.pop(0)
                        inventory.pop(0)
                        inventory.append(new_fusion_weapon)
                        
                        print("\n>> Dung hợp vũ khí thành công!")
                        print(f"Đã xóa khỏi kho: {wp1.name.title()}")
                        print(f"Đã xóa khỏi kho: {wp2.name.title()}\n")
                        print(f"Vũ khí mới: {new_fusion_weapon.name}")
                        print("Loại: Weapon")
                        print(f"Cấp cường hóa: {new_fusion_weapon.upgrade_level}")
                        print(f"Sát thương tổng: {new_fusion_weapon.calculate_total_damage()}")

            case "6":
                print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng!")
                break
                
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6.")

if __name__ == "__main__":
    main()