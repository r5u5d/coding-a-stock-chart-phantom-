#make the new trading day thing/ moving scrolling candlestick chart
#buy and sell function



import pygame


import random
pygame.init()
now = pygame.time.get_ticks()
screen = pygame.display.set_mode((800,600))
clock = pygame.time.Clock()
running = True
stock_price = 100
close_price = 100
close= 0
change_orders = 0
open_price = 100
tick = 1.0
open_candle = 1000
price_list = []
next_candle_close = now + 1000
volume_imbalance = 0
current_high = stock_price
current_low = stock_price
move_candle = now + 10000

font = pygame.font.Font(None, 24)
bids = []  #buyers best price
wick = []
asks = [] #sellers best price
candles = []
def order_book(levels:  int = 6):
    bids.clear()
    asks.clear()
    for i in range(1,levels + 1):
        bids.append({
            "bid_price" : stock_price-(tick*i),
            "bid_volume" : random.randint(10,120)
        })
        asks.append({
            "ask_price" : stock_price+(tick*i),
            "ask_volume" : random.randint(10,120)
        })


def price(change_orders,now,volume_imbalance,stock_price):
    if now > change_orders:
        order_book()
      
        absorption = random.uniform(0.00001,0.3)
        mid_price = (bids[0]['bid_price'] + asks[0]['ask_price'])/2
        volume_imbalance += ((bids[0]['bid_volume'] - asks[0]['ask_volume']) /(abs(bids[0]['bid_volume']) + abs(asks[0]['ask_volume'])))
        if volume_imbalance > mid_price - bids[0]['bid_price'] :         
            change = mid_price-bids[0]['bid_price'] + volume_imbalance + absorption    
            stock_price += change /10
            volume_imbalance -= absorption + volume_imbalance/10
        elif volume_imbalance < mid_price - asks[0]['ask_price']:
            change = mid_price - asks[0]['ask_price'] + volume_imbalance  -absorption
            stock_price += change/10
            volume_imbalance += absorption - volume_imbalance/10
        stock_price = random.uniform(-2,2) + stock_price


        change_orders = now + 200
    return stock_price,change_orders,volume_imbalance
   

candle_x = 0
class candlestick():
    def __init__(self,open_price,close_price,candle_x,current_high,current_low):
        open_x = 20 + candle_x
        width = 16
        open_y = 300 - (max(open_price, close_price) - 100) * 12
        height = max(6, abs(close_price - open_price) * 12)
        self.rect = pygame.Rect(open_x,open_y,width,height) 
        self.close_price = close_price
        self.high_y = 300 - (current_high - 100) * 12
        self.low_y = 300 - (current_low - 100) * 12
        
    def draw_candle(self,target_surface):
        pygame.draw.line(target_surface,(255,255,255),(self.rect.x + self.rect.width//2,self.high_y),(self.rect.x + self.rect.width//2,self.low_y),2)
        pygame.draw.rect(target_surface,(255,255,255),self.rect)
        target_surface.blit(font.render(f"{self.close_price:.2f}", True, (255, 255, 255)), (self.rect.x, self.rect.y - 20)) 

while running:
    screen.fill((0,0,0))
    now = pygame.time.get_ticks()
    current_high = max(current_high, stock_price)
    current_low = min(current_low, stock_price)
   
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_RETURN:
                running = False
    if now >= next_candle_close:
        
        close_price = stock_price
        candles.append(candlestick(open_price,close_price,candle_x,current_high,current_low))
        price_list.append(stock_price)
        candle_x += 22
        open_price = close_price
        next_candle_close = now + 1000
        current_high = stock_price
        current_low = stock_price
            

    for c in candles:
        c.draw_candle(target_surface=screen)
    if now >= move_candle:
        for c in candles:
            c.rect.x -= 88
        candle_x -= 88
        move_candle = now + 10000
    
    screen.blit(font.render(f"{stock_price:.2f}", True, (255, 255, 255)), (100, 10))

    stock_price,change_orders,volume_imbalance = price(change_orders,now,volume_imbalance,stock_price)
    
    if volume_imbalance > 5:
        volume_imbalance = 5
    elif volume_imbalance < -5:
        volume_imbalance = -5

    pygame.display.flip()
    clock.tick(60)