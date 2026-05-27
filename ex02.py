# Sử dụng sai toán tử logic or vì, khi xét điều kiện ở tiêu chí "đồng thời" thì 
# chúng ta phải sử dụng toán tử and để máy tính hiểu được phải thỏa mãn cả hai vế lệnh mới 
# được thực thi thay vì chỉ một trong 2 thỏa mãn (or)

# code fix
print('-----BLOOD DONOR SCREENING SYSTEM-----')
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print('ĐỦ ĐIỀU KIỆN')
else:
    print('KHONG ĐỦ ĐIỀU KIỆN')