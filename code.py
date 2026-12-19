# Task 1
# Дана кольцевая последовательность митохондриального генома манула в
# формате FASTA; позиция начала репликации ori (нумерация с 1) задана в файле
# ori.txt. Необходимо вывести повёрнутую последовательность, начинающуюся с
# позиции ori, в формате FASTA (имя исходное с суффиксом _rotated) и её длину.

# Рабоа с txt файлом:

with open ('ori.txt', 'r') as ori:  # Открывает файл ori.txt для чтения и
                                    # ставит курсор ori в начале документа.
  
  ori_pos = int(ori.read().strip()) # ori читает документ, убирает висящие
                                    # пробелы с начала и с конца строчки. Значение строки код задает как целочисленное.
                                     # Записывает результат в переменную ori_pos. Результат - это число позиции точки ori.
  
  print(ori_pos) # выводит в консоли значение переменной ori_pos
  
start_idx = ori_pos - 1 # Так как индексация в Phyton начинается с 0, а нумерация
                        # последовательности в FASTA файле с 1, то для верного вычесления учитывает индекс
                        # позиции точки ori, который будет на единицу меньше самой позиции. Записывает индекс
                        # в переменную start_idx.

print(start_idx) # Выводит значение переменной start_idx

# Работа с FASTA файлом:

with open ('mito.fa', 'r') as fasta_file:

  header = fasta_file.readline().lstrip('>').strip()

  seq_parts = []    # В список собираем куски последовательности 

  for line in fasta_file:             # перебираем все оставшиеся строки
      seq_parts.append(line.strip())  # очищаем от \n и добавляем в список
  seq = ''.join(seq_parts)            # склеиваем все куски в одну строку

  print(header)
  print(len(seq))
  print(seq[:20])

# Ротация:

rotated_seq = seq[start_idx:] + seq[:start_idx]    # склеиваем срезы
new_header = header + "_rotated"    # склеиваем строки

print(new_header)
print(len(rotated_seq))
print(rotated_seq[:20])

# Новый FASTA файл

with open ('mito_rotated.fa', 'w') as output_file:  # создаем новый файл с возможностью записи

    output_file.write('>' + new_header + '\n')  # записываем в файл заголовок

    line_size = 60  # определяем длинну строки

    for i in range(0, len(rotated_seq), line_size):
        line = rotated_seq[i:i+line_size]  # делаем срезы размером 60
        output_file.write(line + '\n')  # записываем срезы в файл построчно
