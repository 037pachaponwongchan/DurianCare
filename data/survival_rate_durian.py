import matplotlib.pyplot as plt
import numpy as np

# ข้อมูลเกี่ยวกับอัตราการรอดชีวิตของต้นทุเรียนจากโรคราสีชมพู
years = ['ปีที่ 1', 'ปีที่ 2', 'ปีที่ 3', 'ปีที่ 4', 'ปีที่ 5']
survival_rate = [85, 75, 70, 65, 60]  # อัตราการรอดชีวิตเป็นเปอร์เซ็นต์

# สร้างกราฟเส้น
plt.figure(figsize=(10, 6))
plt.plot(years, survival_rate, marker='o', linestyle='-', color='green', label='อัตราการรอดชีวิต (%)')
plt.title('อัตราการรอดชีวิตของต้นทุเรียนจากโรคราสีชมพู', fontname='Tahoma', fontsize=16)
plt.xlabel('ปี', fontname='Tahoma', fontsize=14)
plt.ylabel('อัตราการรอดชีวิต (%)', fontname='Tahoma', fontsize=14)
plt.grid(True, linestyle='--', alpha=0.7)
plt.xticks(years, fontname='Tahoma', fontsize=12)
plt.ylim(50, 100)
plt.legend()
plt.show()
