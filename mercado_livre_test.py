from playwright.sync_api import sync_playwright

class Mercado_Livre:

    def __init__(self):
        self.p = sync_playwright().start()
        self.browser = self.p.chromium.launch(headless=False)
        self.page = self.browser.new_page()

    def open_browser(self):
        self.page.goto('https://www.mercadolivre.com.br/')

    def search_item(self):
        locator = self.page.locator("#cb1-edit")
        locator.fill('Samsung tab')
        self.page.locator(".nav-search-btn").click()
    
    def select_items(self):
        self.page.wait_for_selector('.ui-search-layout__item')
        self.products = self.page.locator('.ui-search-layout__item').all()
    
    def check_name(self):
        for product in self.products[:10]:
            name = product.locator('.poly-component__title').inner_text()
            #//*[@id="_R_85dcj6e_"]/div[2]/h3/a/text()
            print(name)
    
    def check_price(self):
        for product in self.products[:10]:
            price = product.locator('.andes-money-amount__fraction').first.inner_text()
            #<span class="andes-money-amount__fraction" aria-hidden="true" data-andes-money-amount-fraction="true">1.199</span>
            print(price)
    
    def download_image(self):
        for i, product in enumerate (self.products[:10], start=1):
            product.locator('.poly-component__picture').first.screenshot(path=f"img{i}.png")

    def close(self):
        self.browser.close()
        
if __name__ == "__main__":
    ml = Mercado_Livre()
    ml.open_browser()
    ml.search_item()
    ml.select_items()
    ml.check_name()
    ml.check_price()
    ml.download_image()
    ml.close()