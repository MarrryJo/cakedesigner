# === Stage 18: Месячный отчёт ===
# Project: CakeDesigner
from datetime import datetime


class MonthlyReport:
    def __init__(self, current_month_data, previous_month_data):
        self.current_month_data = current_month_data
        self.previous_month_data = previous_month_data

    @staticmethod
    def _get_current_month():
        return datetime.now().strftime('%Y-%m')

    @staticmethod
    def _get_previous_month():
        now = datetime.now()
        if now.day == 1:
            previous_month = now.month - 1
            previous_year = now.year - 1 if now.month == 1 else now.year
        else:
            previous_month = now.month
            previous_year = now.year
        return datetime(now.year, previous_month, 1).strftime('%Y-%m')

    def generate_report(self):
        current_total = self.current_month_data.get_total_cakes()
        previous_total = self.previous_month_data.get_total_cakes()
        current_revenue = self.current_month_data.get_total_revenue()
        previous_revenue = self.previous_month_data.get_total_revenue()
        current_avg = self.current_month_data.get_average_cake_price()
        previous_avg = self.previous_month_data.get_average_cake_price()

        print(f"Месячный отчёт за {self._get_current_month()}")
        print("-" * 40)
        print(f"Продано тортов: {current_total}")
        print(f"Выручка: {current_revenue} руб.")
        print(f"Средняя цена торта: {current_avg} руб.")
        print("-" * 40)

        if previous_total > 0:
            revenue_growth = ((current_revenue - previous_revenue) /
                              previous_revenue) * 100
            avg_growth = ((current_avg - previous_avg) /
                          previous_avg) * 100
            print(f"Изменение выручки по сравнению с "
                  f"{self._get_previous_month()}: {revenue_growth:.1f}%")
            print(f"Изменение средней цены по сравнению с "
                  f"{self._get_previous_month()}: {avg_growth:.1f}%")
        else:
            print(f"По сравнению с {self._get_previous_month()} данные отсутствуют")


class MonthlyData:
    def __init__(self, month):
        self.month = month
        self.sales = []

    def add_sale(self, cake_name, cake_price):
        self.sales.append({'name': cake_name, 'price': cake_price})

    def get_total_cakes(self):
        return len(self.sales)

    def get_total_revenue(self):
        return sum(sale['price'] for sale in self.sales)

    def get_average_cake_price(self):
        if not self.sales:
            return 0
        return self.get_total_revenue() / len(self.sales)
