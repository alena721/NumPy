import numpy as np
#1
np.random.seed(42)

f = open(r'C:\python\dz4_array.txt', 'w', encoding='utf-8')

stock = np.random.randint(30,81, size=(50,12))

np.savetxt(f, stock, fmt="%d",
           header='''1.2 создаю массив stock из случайных целых чисел 30-80, для этого использую random.randint, 
размерность массива указываю через size, т.к. двумерный использую кортеж (строки, столбцы)\n''')

seasonality = np.array([1.5,1.5,1.5,0.8,0.8,0.8,1.2,1.2,1.2,1.0,1.0,1.0])

ss = np.round(stock*seasonality).astype(int)

np.savetxt(f, ss, fmt="%4d",
           header='''\n1.4 применяю сезонность к stock, округляю до целых с помощью round 
и преобразую вещественный тип в целочисленный с помощью astype(np.int64)\n''')

#print(ss, '\t')

#2
is_low = ss < 40
#print(is_low)

low_stock_months = np.sum(is_low,axis=1)

np.savetxt(f,low_stock_months, fmt="%4d", 
           header='''\n2.2 в пункте 2.1 мы создали маску для фильтрации месяцев с остатком < 40 
массив is_low булевый поэтому каждый дефицит =1, находим сумму по строкам и получаем кл месяцев 
дефицита для каждого товара\n''')

index = np.array([], dtype=np.int64)
count = 0
for i in low_stock_months:
    if i >= 3:
        index = np.append(index,count)
    count +=1

np.savetxt(f,index, fmt="%4d",
           header='''\n2.3 создаем целочисленный массив index для подсчета, идем по массиву 
low_stock_months, в котором хрантся кл месяцев дифицита для каждого товара(т.е. 50 чисел), 
если число >= 3 добавляем index этого товара в массив\n''')

#3
updated_stock = np.where(ss < 40, ss+50, ss)

np.savetxt(f,updated_stock, fmt="%4d",
           header='''\n3.2 если остаток < 40, то + 50. 
Используем where(условие, если выполняется, если не выполняется), 
наш результат - updated_stock = np.where(ss < 40, ss+50, ss(т.е. оставлчяем как есть))\n''')

#4
updated_stock1  = updated_stock.reshape(50,4,3)   

f.write(f'''\n4.1 меняем размерность массива на (50,4,3), 
получаем массив с акуратным размеделием каждого товара на кварталы\n''')
for i, row in enumerate(updated_stock1): # i  номер товара
    f.write(f'[\n')
    for q, quarter in enumerate(row): # q номер квартала
        f.write(f' '.join(f'{x:4d}' for x in quarter) + '\n')
    f.write(f']\n')


    
quarterly_avg = np.round(np.mean(updated_stock1, axis = 2),2)

np.savetxt(f, quarterly_avg, fmt="%7.2f", 
           header='''\n4.2 вычисляем средний остаток каждого товара по кварталам,
находм среднее арифметическое по оси 2 (3 месяца в квартале), округляем до 2 знаков,итоговая форма (50,4)\n''')


index_max4 = np.argmax(quarterly_avg[:, 3]) 

np.savetxt(f, [index_max4], fmt="%d", 
           header='''\n4.3 ищем товар с максимальным средним остатком в 4м квартале,
np.argmax по последнему столбцу quarterly_avg, индекс = idx_max4, значение = quarterly_avg[idx_max4, 3]\n''')


 # std по 12 месяцам исходного массива
std_base = np.std(updated_stock, axis=1) # разброс остатков за 12 месяцев для каждого товара

np.savetxt(f, std_base, fmt="%.2f", 
           header='''\n4.4 вычисляем стандартное отклонение базового спроса -
np.std по axis=1 (12 месяцев) для каждого из 50 товаров\n''')


std_avg_sort = np.argsort(std_base)

np.savetxt(f, std_avg_sort, fmt="%d", 
           header='''\n4.4 через np.argsort сортирует по возрастанию, 
в начале самые стабильные(маленькие), в конце самые нестабильные(большие), выводятся индексы товаров\n''')

avg_sort1 = std_avg_sort[:3]
avg_sort2 = std_avg_sort[-3:]

print(avg_sort1,avg_sort2)

np.savetxt(f, avg_sort1, fmt="%d", 
           header='\nтри товара с самыми стабильными отклонениями:\n')
np.savetxt(f, avg_sort2, fmt="%d", 
           header='\nтри товара с самыми нестабильными отклонениями:\n')


f.close()









