import pygame
import random
pygame.init()
screen = pygame.display.set_mode((800,600))
clock = pygame.time.Clock()
running = True
x=10
y=29
width=30
height =30
stock_price = 100
close= 0
change_orders = 0
open = 100
tick = 1.0
volume_imbalance = 0
now = pygame.time.get_ticks()
bids = []  #buyers best price

asks = [] #sellers best price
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
   



def price(open,close,change_orders,now,volume_imbalance,stock_price):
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
            stock_price -= change/10
            volume_imbalance += absorption - volume_imbalance/10


        change_orders = now + 200
    return stock_price,change_orders,volume_imbalance
   
def price_decider():
    pass


class candlestick():
    def __init__(self,x,y,width,height):
        self.rect = pygame.Rect(x,y,width,height)  
    def draw_candle(self,target_surface):
        pygame.draw.rect(target_surface,(255,255,255),self.rect)
candle = candlestick(x,y,width,height)
candle_1second = 0
while running:
    now = pygame.time.get_ticks()
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_RETURN:
                running = False
    candlestick(x,y,width,height)
    candle.draw_candle(screen)
    order_book()
    stock_price,change_orders,volume_imbalance = price(open,close,change_orders,now,volume_imbalance,stock_price)

    if volume_imbalance > 5:
        volume_imbalance = 5
    elif volume_imbalance < -5:
        volume_imbalance = -5

    if now > candle_1second:
        close=stock_price
        print(close)
        open = stock_price
        print(open)
        candle_1second = now +5000


    pygame.display.flip()
    clock.tick(60)