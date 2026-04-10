'''exemplo de varredura usando Scrapy para capturar citações e autores de um site de teste. O código define um spider que inicia a partir de uma URL, extrai as informações desejadas e segue para a próxima página, se disponível. Os resultados são salvos em um arquivo JSON.'''

import scrapy
from scrapy.crawler import CrawlerProcess
from scrapy.utils.log import configure_logging


class MeuSpider(scrapy.Spider):
    name = "varredura_exemplo"
    start_urls = [
        "https://quotes.toscrape.com"  # Site de teste seguro para scraping
    ]

    def parse(self, response):
        # Captura todas as citações e autores
        for quote in response.css("div.quote"):
            yield {
                "texto": quote.css("span.text::text").get(),
                "autor": quote.css("small.author::text").get(),
                "tags": quote.css("div.tags a.tag::text").getall()
            }

        # Segue para a próxima página, se existir
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, self.parse)


if __name__ == "__main__":
    # Configura logs para evitar excesso de mensagens
    configure_logging({'LOG_FORMAT': '%(levelname)s: %(message)s'})

    # Cria e executa o processo do Scrapy
    process = CrawlerProcess(settings={
        "FEEDS": {
            "resultado.json": {"format": "json", "overwrite": True},  # Salva em JSON
        },
        "USER_AGENT": "Mozilla/5.0 (compatible; VarreduraBot/1.0)",
        "ROBOTSTXT_OBEY": True,  # Respeita robots.txt
    })

    process.crawl(MeuSpider)
    process.start()
