import scrapy
from bookscrapper.items import BookItem

# class BookspiderSpider(scrapy.Spider):
    name = "bookspider"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com"]

    def parse(self, response):

       
        # for boook in books: # books = response.css('article.product_pod')
        #     yield{
                # "url": 
            }
            # relative_url = book.css('h3 a::attr(href)').get()
            # if "catalogue/" in relative_url:
            #     next_book = "htpps://books.toscrape.com/" + relative_url
            # else:
            #     next_book = "htpps://books.toscrape.com/catalogue/" + relative_url
            # yield response.follow(next_book, callback = self.book_parse)
            

        # next_page=response.css("li.next a::attr(href)").get()
        # if next_page:
        #     if "catalogue/" in next_page:

        #         next_page_url ="htpps://books.toscrape.com/" + next_page
        #     else:
        #         next_page_url= "htpps://books.toscrape.com/catalogue" + next_page
        #     yield response.follow(next_page_url, callback = self.parse)

    # def book_parse(self,  response):

    #     tables = response.css('.table tr')
    #     yield{
    #     "url" :response.url,
    #     "title" : response.css("div.product_main h1::text").get(),
    #     "price" :  response.css(".product_main p.price_color::text").get(), 
    #     "category" :response.xpath("//ul[@class ='breadcrumb']/li[@class ='active']/preceding-sibling::li[1]/a/text()").get(),
    #     "stars" : response.css("p.star-rating").attrib['class'],
    #     "product_type" :response.xpath("//ul[@class ='breadcrumb']/li[@class ='active']/preceding-sibling::li[2]/a/text()").get(),
    #     "product_description" : response.xpath("//div[@id ='product_description']/following-sibling::p/text()").get(),
    #     "price_excl_tax" :tables[2].css(" td::text").get(),
    #     "price_incl_tax" :tables[3].css("td::text").get(),
    #     "tax" : tables[4].css(" td::text").get(),
    #     "availability" : tables[5].css(" td::text").get(),
    #     "reviews":tables[6].css(" td::text").get()

    #     }


    


    # item = BookItem()
   
    
     

    
    

    
    # item['url'] =url,
    # item['title']= title,
    # item['price']= price,
    # item['category']=category,
    # item['stars']= stars,
    # item['product_type']=product_type,
    # item['product_description'] = product_description,
    # item['price-excl_tax']= price_excl_tax,
    # item['price_incl_tax']= price_incl_tax,
    # item['tax']=tax,
    # item['availability'] = availability,
    # item['reviews'] = reviews
    # yield item
