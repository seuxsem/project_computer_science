import os
import numpy as np
import matplotlib.pyplot as plt
from load_data import read_csv_file


def count_rows(data): #количество строк в таблице
    return len(data)


def count_all_fatalities(data): #общее количество погибших
    s = 0
    for item in data:
        s = s + item['fatalities']
    return s


def count_by_transport(data): #количество погибших по видам транспорта
    res = {}
    for item in data:
        t = item['transport_type']
        if t not in res:
            res[t] = 0
        res[t] = res[t] + item['fatalities']
    return res


def find_max_category(res): #самое большое число погибших
    max_name = ''
    max_val = -1
    for name in res:
        if res[name] > max_val:
            max_val = res[name]
            max_name = name
    return max_name, max_val


def count_by_month(data): #кол-во авиапроисшествий в кажом месяце
    months = {}
    for i in range(1, 13):
        months[i] = 0
    for item in data:
        m = item['month']
        months[m] = months[m] + 1
    return months


def compare_regions(data, reg1, reg2): #сравнение по кол-ву погибших (Бермудский треугольник и Багамские острова)
    count1 = 0
    count2 = 0
    for item in data:
        if item['region'] == reg1:
            count1 = count1 + item['fatalities']
        if item['region'] == reg2:
            count2 = count2 + item['fatalities']
    return count1, count2


def calc_avg_percent(data): #средний процент погибших, находихшихся на борту
    total_percent = 0
    n = 0
    for item in data:
        if item['aboard'] > 0:
            p = (item['fatalities'] / item['aboard']) * 100
            total_percent = total_percent + p
            n = n + 1
    return total_percent / n


def numpy_part(data): #анализ чисел
    lst = []
    for item in data:
        lst.append(item['fatalities'])

    values = np.array(lst)
    print(values.shape)
    print(values.mean(), values.max())

    above_average = values[values > values.mean()]
    print(len(above_average))

    #таблица NumPy из двух числовых столбцов: aboard и fatalities
    lst2 = []
    for item in data:
        lst2.append([item['aboard'], item['fatalities']])

    table = np.array(lst2)
    print(table.shape)
    print(table[:3, :2])


def make_charts(data, months, by_transport): #создание графиков
    if not os.path.exists('charts'): #проверка и создание
        os.makedirs('charts')

    #линия - значение по месяцам
    x1 = list(months.keys())
    y1 = list(months.values())
    fig, ax = plt.subplots()
    ax.plot(x1, y1, marker='o')
    ax.set_title('Количество происшествий по месяцам')
    ax.set_xlabel('Месяц')
    ax.set_ylabel('Количество случаев')
    ax.set_xticks(x1)
    fig.savefig('charts/by_month.png', dpi=160, bbox_inches='tight') #поля
    plt.close(fig)

    #столбцы - значение по категориям
    categories = list(by_transport.keys())
    values = list(by_transport.values())
    fig, ax = plt.subplots()
    ax.bar(categories, values)
    ax.set_ylim(bottom=0) #граница с нуля
    ax.set_title('Погибшие и пропавшие по видам транспорта')
    ax.set_xlabel('Вид транспорта')
    ax.set_ylabel('Количество человек')
    fig.savefig('charts/by_category.png', dpi=160, bbox_inches='tight') 
    plt.close(fig)

    #гистограмма - распределение числового столбца
    all_fat = []
    for item in data:
        all_fat.append(item['fatalities'])
    fig, ax = plt.subplots()
    ax.hist(all_fat, bins=15) #группы
    ax.set_title('Распределение числа погибших в одном случае')
    ax.set_xlabel('Погибло человек')
    ax.set_ylabel('Частота')
    fig.savefig('charts/histogram_fatalities.png', dpi=160, bbox_inches='tight')
    plt.close(fig)

    #точки (scatter) - два числовых столбца
    all_aboard = []
    for item in data:
        all_aboard.append(item['aboard'])
    fig, ax = plt.subplots()
    ax.scatter(all_aboard, all_fat)
    ax.set_title('Люди на борту и число погибших')
    ax.set_xlabel('Всего на борту')
    ax.set_ylabel('Погибло человек')
    fig.savefig('charts/scatter_aboard_fatalities.png', dpi=160, bbox_inches='tight')
    plt.close(fig)


def main(): #связь и анализ
    data = read_csv_file('data/source.csv')

    n_rows = count_rows(data)
    all_dead = count_all_fatalities(data)
    by_tr = count_by_transport(data)
    top_tr, top_val = find_max_category(by_tr)
    months = count_by_month(data)
    r1, r2 = compare_regions(data, 'Бермудский треугольник', 'Багамские острова')
    avg_p = calc_avg_percent(data)

    ans = []
    ans.append('Строк в файле: ' + str(n_rows))
    ans.append('Всего погибших и пропавших: ' + str(all_dead) + ' чел.')
    ans.append('Категория с самым большим числом жертв: ' + top_tr + ' (' + str(top_val) + ' чел.)')
    ans.append('Происшествий в октябре: ' + str(months[10]))
    ans.append('Погибших в Бермудском треугольнике: ' + str(r1) + ' чел.')
    ans.append('Погибших на Багамских островах: ' + str(r2) + ' чел.')
    ans.append('Средняя доля погибших на борту: ' + str(round(avg_p, 1)) + '%')

    text = '\n'.join(ans)
    print(text)
    print('-------------------------------------')

    if not os.path.exists('results'):
        os.makedirs('results')

    out = open('results/answers.txt', mode='w', encoding='utf-8')
    out.write(text + '\n')
    out.close()

    numpy_part(data)
    make_charts(data, months, by_tr)


main()
