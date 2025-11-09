import yfinance as yf
import csv


def get_stock_data():
    # Список тикеров компаний
    tickers = ['NVDA', 'GOOGL', 'AAPL', 'AMZN', 'MSFT', 'TSLA', 'META', 'NFLX',
              'BA', 'V', 'JPM', 'BAC', 'DIS', 'PYPL', 'ADBE', 'INTC', 'ORCL', 'CSCO', 'PEP', 'KO']

    # Загружаем данные для всех тикеров
    stock = yf.Tickers(tickers)
    hist = stock.history(period='1mo', start='2024-08-01', end='2024-09-01')  # Получаем исторические данные

    for ticker in tickers:
        # Извлекаем только значения цены закрытия для текущего тикера и округляем до 2 знаков
        close_prices = [round(price, 2) for price in hist['Close'][ticker].values]

        # Записываем только цены закрытия в CSV файл для каждого тикера
        with open(f'{ticker}_close_prices.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Close'])  # Заголовок CSV файла
            for price in close_prices:
                writer.writerow([price])

        print(f"Данные по {ticker} успешно сохранены в {ticker}_close_prices.csv")


# Запуск функции
get_stock_data()
