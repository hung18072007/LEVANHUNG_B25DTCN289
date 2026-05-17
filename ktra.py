
def is_even(n):
    return n % 2 == 0

def factorial(n):
    if n < 0:
        return "Không tính được giai thừa cho số âm!"
    ket_qua = 1
    for i in range(1, n + 1):
        ket_qua *= i
    return ket_qua

def reverse_string(s):
    return s[::-1]

def count_vowels(s):
    vowels = "aeiouAEIOU" 
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count
def sum_digits(n):
    if n < 0:
        return "Vui lòng nhập số nguyên dương!"
    tong = 0
    while n > 0:
        tong += n % 10
        n //= 10
    return tong
def main():
    while True:
        print("         MENU CHƯƠNG TRÌNH")
        print("1. Kiểm tra số chẵn/lẻ")
        print("2. Tính giai thừa của một số nguyên dương")
        print("3. Đảo ngược chuỗi")
        print("4. Đếm số nguyên âm trong chuỗi")
        print("5. Tính tổng các chữ số của một số nguyên dương")
        print("0. Thoát chương trình")
        try:
            choice = int(input("Mời bạn chọn chức năng (0-5): "))
        except ValueError:
            print("Lỗi: Vui lòng nhập vào một số nguyên từ 0 đến 5!")
            continue
            
        print("-" * 30)
        if choice == 1:
            try:
                n = int(input("Nhập một số nguyên: "))
                if is_even(n):
                    print(f"Kết quả: {n} là Số chẵn")
                else:
                    print(f"Kết quả: {n} là Số lẻ")
            except ValueError:
                print("Lỗi: Đầu vào phải là một số nguyên!")
                
        elif choice == 2:
            try:
                n = int(input("Nhập một số nguyên dương: "))
                if n < 0:
                    print("Lỗi: Số nhập vào phải là số nguyên dương!")
                else:
                    print(f"Kết quả: {n}! = {factorial(n)}")
            except ValueError:
                print("Lỗi: Đầu vào phải là một số nguyên!")
                
        elif choice == 3:
            s = input("Nhập vào một chuỗi: ")
            print(f"Chuỗi đảo ngược là: {reverse_string(s)}")
            
        elif choice == 4:
            s = input("Nhập vào một chuỗi: ")
            print(f"Số lượng ký tự nguyên âm trong chuỗi là: {count_vowels(s)}")
            
        elif choice == 5:
            try:
                n = int(input("Nhập một số nguyên dương: "))
                if n < 0:
                    print("Lỗi: Số nhập vào phải là số nguyên dương!")
                else:
                    print(f"Tổng các chữ số của {n} là: {sum_digits(n)}")
            except ValueError:
                print("Lỗi: Đầu vào phải là một số nguyên!")
                
        elif choice == 0:
            print("Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
            break
            
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 0 đến 5.")

if __name__ == "__main__":
    main()