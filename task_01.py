import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__number_items += 1
            self.__name_items.append(name)

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.__number_items -= 1
            self.__name_items.remove(name)
    def check_amount(self):
        total = []
        discount_index = 0.9
        for item in self.__name_items:
            total.append(self.__item_price[item])
        sum_total = sum(total)
        sum_total_discounted = sum_total * discount_index
        if len(self.__name_items) > 10:
            return sum_total_discounted
        else:
            return sum_total

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []

        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)

        for item in twenty_percent_tax:
            total.append(self.__item_price[item])

        result = sum(total) * 0.2
        if len(self.__name_items) > 10:
            return result * 0.9
        else:
            return result

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []

        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)

        for item in ten_percent_tax:
            total.append(self.__item_price[item])

        result = sum(total) * 0.1
        if len(self.__name_items) > 10:
            return result * 0.9
        else:
            return result

    def total_tax(self):
        tax_10 = self.ten_percent_tax_calculation()
        tax_20 = self.twenty_percent_tax_calculation()
        return tax_10 + tax_20

    @staticmethod
    def get_telephone_number(telephone_number):
        if type(telephone_number) is not int:
            raise ValueError('Необходимо ввести цифры')

        string_telephone = str(telephone_number)
        if len(string_telephone) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')

        return f'+7{string_telephone}'

    @staticmethod
    def get_date_and_time():
        date_and_time = []
        date = []
        now = datetime.datetime.now()
        date.append(['часы', lambda x: x.hour])
        date.append(['минуты', lambda x: x.minute])
        date.append(['день', lambda x: x.day])
        date.append(['месяц', lambda x: x.month])
        date.append(['год', lambda x: x.year])

        for k, v in date:
            value = v(now)
            date_and_time.append(f'{k}: {value}')
        return date_and_time



