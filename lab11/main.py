import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

# #1
# days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
# visitors = [42, 55, 61, 58, 76, 33, 18]

# fig, ax = plt.subplots()
# ax.plot(days, visitors, marker='o')
# ax.set_title('Посещения библиотеки за неделю')
# ax.set_xlabel('День недели')
# ax.set_ylabel('Посетители, чел.')
# ax.grid()

# plt.savefig(charts/'01_library.png', dpi=150)
# plt.show()



# #4
# study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
# test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

# fig, ax = plt.subplots()
# ax.scatter(study_hours, test_score, s=70)
# ax.set_title('Подготовка и результат теста')
# ax.set_xlabel('Подготовка, часы')
# ax.set_ylabel('Баллы')

# plt.savefig(charts/'04_study_score.png', dpi=150)
# plt.show()


#5
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, axes = plt.subplots(1, 2)

fig.subtitle('Данные студенческого кампуса')
axes[0].plot(days, visitors, marker='o')
axes[0].set_title('Посещения библиотеки за неделю')
axes[0].set_xlabel('День недели')
axes[0].set_ylabel('Посетители, чел.')
axes[0].grid()

axes[1].bar()
axes[1].bar_title('Запись на факультативы')
axes[1].bar_xlabel('Факультатив')
axes[1].bar_ylabel('Студенты, чел.')
axes[1].grid()

plt.savefig(charts/'05_two_panels.png', dpi=150)