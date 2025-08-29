import yfinance as e


cotacao = e.Ticker("PETR4.SA")

preco = cotacao.info['regularMarketPrice']

print(f"O preço atual da ação PETR4.SA é: R$ {preco}")

print("Programa finalizado")