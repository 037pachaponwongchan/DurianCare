import matplotlib.pyplot as plt

# ข้อมูลเกี่ยวกับอัตราการติดเชื้อและการรอดชีวิตจากโรค Fusarium solani
years = ['ปีที่ 1', 'ปีที่ 2', 'ปีที่ 3', 'ปีที่ 4', 'ปีที่ 5']
infection_rate = [20, 35, 45, 55, 65]  # อัตราการติดเชื้อ (%)
survival_rate = [80, 70, 60, 50, 40]   # อัตราการรอดชีวิต (%)

# สร้างกราฟ
plt.figure(figsize=(12, 6))
plt.plot(years, infection_rate, marker='o', linestyle='-', color='red', label='อัตราการติดเชื้อ (%)')
plt.plot(years, survival_rate, marker='o', linestyle='-', color='green', label='อัตราการรอดชีวิต (%)')

plt.title('อัตราการติดเชื้อและการรอดชีวิตจากโรค Fusarium solani', fontname='Arial', fontsize=16)
plt.xlabel('ปี', fontname='Arial', fontsize=14)
plt.ylabel('เปอร์เซ็นต์ (%)', fontname='Arial', fontsize=14)
plt.grid(True, linestyle='--', alpha=0.7)
plt.xticks(years, fontname='Arial', fontsize=12)
plt.ylim(0, 100)
plt.legend()
plt.show()
