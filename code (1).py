# Task 2
# Дан VCF-файл с SNP манула и FASTA-файл с референсной последовательностью скаффолда.
# Среди транзиций C→T и G→A необходимо посчитать число CpG- ассоциированных замен: для
# C→T следующая буква референса после позиции варианта должна быть G, для G→A предыдущая
# буква референса должна быть C. Вывести число CpG-ассоциированных замен, число остальных
# транзиций (A↔G, C↔T) и число трансверсий.


# Работа с FASTA файлом:

with open('reference.fa', 'r') as fasta_file:

    header = fasta_file.readline().lstrip('>').strip()

    seq_parts = []    # В список будем собирать куски последовательности

    for line in fasta_file:            # перебираем все оставшиеся строки
        seq_parts.append(line.strip()) # очищаем от \n и добавляем в список
    scaffold_seq = ''.join(seq_parts)  # склеиваем все куски в одну строку

    print(header)
    print(len(scaffold_seq))

# Классификация мутаций

  # множество всех возможных транзиций (пары REF→ALT)
transitions = {('A', 'G'), ('G', 'A'), ('C', 'T'), ('T', 'C')}

  # множество всех возможных трансверсий
transversions = {
    ('A', 'C'), ('C', 'A'),
    ('A', 'T'), ('T', 'A'),
    ('G', 'C'), ('C', 'G'),
    ('G', 'T'), ('T', 'G')
}

# Счетчики

cpg_count = 0          # CpG-ассоциированные замены
transition_count = 0   # остальные транзиции
transversion_count = 0 # трансверсии

# Работа с VCF файлом:

with open('snps.vcf', 'r') as vcf_file:
    count = 0
    for line in vcf_file:

        if line.startswith ('##'):# Пропускаем мусор (строки с ##)
            continue # ← «пропустить и перейти к следующей строке»

        if line.startswith ('#'): # Пропускаем строку заголовка (#CHROM...)
            continue

        box = line.strip().split('\t')  #Разбиваем строку на колонки по табуляции

        chrom = box[0]    # имя скаффолда
        pos = int(box[1]) # позиция (превращаем в число)
        ref = box[3]      # референсная буква
        alt = box[4]      # альтернативная буква

        mutation = (ref, alt)  # Кортеж

# Проверяем тип мутации

        if mutation in transitions:

            # Проверяем, это CpG-ассоциированная замена?
            if ref == 'C' and alt == 'T':

                # Смотрим следующую букву в скаффолде
                if pos < len(scaffold_seq) and scaffold_seq[pos] == 'G':
                    cpg_count += 1
                else:
                    transition_count += 1


            elif ref == 'G' and alt == 'A':

                # Смотрим предыдущую букву в скаффолде
                if pos >= 2 and scaffold_seq[pos - 2] == 'C':
                    cpg_count += 1
                else:
                    transition_count += 1

            else:
                # Все остальные транзиции (A↔G, T→C)
                transition_count += 1

        elif mutation in transversions:
            transversion_count += 1
                
        
print(f"CpG-ассоциированные замены: {cpg_count}")
print(f"Остальные транзиции: {transition_count}")
print(f"Трансверсии: {transversion_count}")

