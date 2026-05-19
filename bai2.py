# bài này dùng sai toán tử logic or 
# lẽ ra phải dùng and để đáp ứng đủ cả 2 điều kiện thì mới được hiến máu 
# nếu chỉ một trong 2 điều kiện đúng thì thành người dưới 18 tuổi hoặc người 30kg cũng được đi hiến máu => vô lý 


print(" --- BLOOD DONOR SCREENING SYSTEM --- ")

donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age > 18 and donor_weight >50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    