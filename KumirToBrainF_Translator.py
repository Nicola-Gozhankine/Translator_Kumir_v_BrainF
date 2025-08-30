class KumirToBrainfuckTranslator:
    def __init__(self):
        # Таблица символов: ключ - имя переменной, значение - номер ячейки памяти
        self.symbol_table = {}
        self.memory_counter = 0 # Счетчик для выделения ячеек памяти
        self.output_code = []   # Сюда будем записывать результирующий код BF

    def assign_memory_cell(self, var_name):
        # Выделяем ячейку памяти для переменной, если ее еще нет
        if var_name not in self.symbol_table:
            self.symbol_table[var_name] = self.memory_counter
            self.memory_counter += 1
        return self.symbol_table[var_name]

    def generate_move_to_cell(self, cell_index):
        # Генерируем код для перемещения указателя к нужной ячейке
        # (из текущего положения в положение 0, а затем к нужной ячейке)
        # Это очень упрощенный и неоптимизированный способ
        self.output_code.append('>' * cell_index)

    def generate_value(self, value):
        # Генерируем код для установки значения в текущей ячейке
        self.output_code.append('+' * value)

    def translate_assignment(self, left, right):
        # Обрабатываем конструкцию вида `a := 5` или `a := b + 2`
        # Очень упрощенно: считаем, что right - это просто число
        cell_idx = self.assign_memory_cell(left)
        self.generate_move_to_cell(cell_idx)
        # Обнуляем текущую ячейку (предполагаем, что она может быть не пуста) [-] 
        self.output_code.append('[-]')
        # Записываем новое значение
        try:
            value = int(right)
            self.generate_value(value)
        except ValueError:
            # Если right - не число, а переменная, нужна более сложная логика
            # Для примера просто пропустим
            pass

    def translate_output(self, var_name):
        # Обрабатываем `вывод a`
        cell_idx = self.assign_memory_cell(var_name)
        self.generate_move_to_cell(cell_idx)
        self.output_code.append('.')

    def translate_input(self, var_name):
        # Обрабатываем `ввод a`
        cell_idx = self.assign_memory_cell(var_name)
        self.generate_move_to_cell(cell_idx)
        self.output_code.append(',')

    def translate(self, kumir_code):
        lines = kumir_code.strip().split('\n')
        for line in lines:
            line = line.strip().lower()
            if line.startswith('вывод'):
                parts = line.split()
                self.translate_output(parts[1])
            elif line.startswith('ввод'):
                parts = line.split()
                self.translate_input(parts[1])
            elif ':=' in line:
                parts = line.split(':=')
                var_name = parts[0].strip()
                expression = parts[1].strip()
                self.translate_assignment(var_name, expression)

        # Возвращаем сгенерированный код как одну строку
        return ''.join(self.output_code)

# Пример использования
if __name__ == "__main__":
    translator = KumirToBrainfuckTranslator()

    # Простейшая программа на псевдо-Кумире
    kumir_source = """
    алг НайтиМаксимум
нач
  цел n, a
  вещ таб m[1:100]  // Объявляем массив с максимальным размером 100
  
  вывод "Введите длину массива: "
  ввод n
  
  // Заполняем массив
  нц для i от 1 до n
    вывод "Введите элемент ", i, ": "
    ввод m[i]
  кц
  
  // Находим максимальный элемент
  a := m[1]  // Предполагаем, что первый элемент - максимальный
  
  нц для i от 2 до n
    если m[i] > a то
      a := m[i]  // Обновляем максимум, если нашли больший элемент
    все
  кц
  
  вывод "Максимальный элемент в массиве: ", a
кон
    """

    brainfuck_code = translator.translate(kumir_source)
    print("Сгенерированный код Brainfuck:")
    print(brainfuck_code)
