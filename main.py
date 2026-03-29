import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
import time

#Замер времени
start_time = time.time()

#Ввод имени файла
filename = input("Введите имя wav-файла: ")

#Чтение файла
try:
    sample_rate, data = wavfile.read(filename)
except Exception:
    print("Ошибка: не удалось прочитать файл!")
    exit()

#Если файл стерео -> берем один канал
if len(data.shape) > 1: #размер массива аудио
    data = data[:, 0] #взять все строки, только первый столбец

print("Частота дискретизации:", sample_rate, "Гц")
print("Общее количество отсчетов:", len(data))

#Ввод количества отсчетов
try:
    n = int(input("Введите количество отсчетов для анализа: "))
except Exception:
    print("Ошибка: нужно ввести число!")
    exit()

#Проверка корректности
if n <= 0:
    print("Ошибка: число должно быть больше 0!")
    exit()

if n > len(data):
    print("Предупреждение: отсчетов слишком много, берем максимум")
    n = len(data)

#Выбор части сигнала
signal = data[:n]

#Ось времени(время каждого отсчета / частоту)
time_axis = np.arange(n) / sample_rate

#1.1 Визуализация отсчетов (по номеру отсчета)
plt.figure() #окно графика
plt.plot(range(n), signal, '*-')
plt.title("Отсчеты звукового сигнала")
plt.xlabel("Номер отсчета")
plt.ylabel("Амплитуда")
plt.grid() #сетка

#1.2 Осциллограмма (сигнал во времени)
plt.figure()
plt.plot(time_axis, signal, '*-')
plt.title("Осциллограмма звукового сигнала")
plt.xlabel("Время (сек)")
plt.ylabel("Амплитуда")
plt.grid()

#1.3 Спектральный анализ (ДПФ, мнимая часть)
fft = np.fft.fft(signal) #преобразуем сигнал в частоты
freq = np.fft.fftfreq(n, d = 1 / sample_rate) #создаем ось частот

imag_part = np.imag(fft)

plt.figure()
plt.plot(freq, imag_part, '*-')
plt.title("Спектральный анализ (мнимая часть ДПФ)")
plt.xlabel("Частота (Гц)")
plt.ylabel("Амплитуда")
plt.grid()

#1.4 Гистограмма
plt.figure()
plt.hist(signal, bins=30)
plt.title("Гистограмма отсчетов сигнала")
plt.xlabel("Амплитуда")
plt.ylabel("Количество")
plt.grid()

# ===== Показ всех графиков =====
plt.show()

# ===== Время выполнения =====
print("Время выполнения:", time.time() - start_time, "секунд")