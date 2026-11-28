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
            "bid_price" : stock_price+(tick*i),
            "bid_volume" : random.randint(10,120)
        })
        asks.append({
            "ask_price" : stock_price-(tick*i),
            "ask_volume" : random.randint(10,120)
        })
   



def price(open,close,change_orders,now,volume_imbalance,stock_price):
    if now > change_orders:
        order_book()
        mid_price = (bids[0]['bid_price'] + asks[0]['ask_price'])/2
        volume_imbalance += (bids[0]['bid_volume'] - asks[0]['ask_volume']) /(bids[0]['bid_volume'] + asks[0]['ask_volume'])
        if volume_imbalance > mid_price - tick/2:
            print("chekc")
            absorption = random.uniform(0.00001,0.3)
            change = mid_price-volume_imbalance + absorption
            stock_price += change 
            volume_imbalance -= absorption
        change_orders += 1000
    return stock_price,change_orders
   
def price_decider():
    pass


class candlestick():
    def __init__(self,x,y,width,height):
        self.rect = pygame.Rect(x,y,width,height)  
    def draw_candle(self,target_surface):
        pygame.draw.rect(target_surface,(255,255,255),self.rect)
candle = candlestick(x,y,width,height)
while running:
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
    
    price(open,close,change_orders,now,volume_imbalance,stock_price)

    print(stock_price)
   
    pygame.display.flip()
    clock.tick(60)