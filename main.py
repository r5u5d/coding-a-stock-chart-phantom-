import pygame
import random
pygame.init()
screen = pygame.display.set_mode((800,600))
clock = pygame.time.Clock()
running = True
open_x=10
open_y=29
width=30
height =30
stock_price = 100
close_price = 100
close= 0
change_orders = 0
open_price = 100
tick = 1.0
open_candle = 1000
volume_imbalance = 0
now = pygame.time.get_ticks()

bids = []  #buyers best price
wick = []
asks = [] #sellers best price
candle = []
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


        change_orders = now + 200
    return stock_price,change_orders,volume_imbalance
   


class candlestick():
    def __init__(self,open_x,open_y,width,height,open_price,close_price,stock_price,x=0):
        
        x+= 16
        
          
        open_x = 20 + x
        width = 16
        open_y = 2*stock_price
        change_height = open_price - close_price
        height = change_height
        self.rect = pygame.Rect(open_x,open_y,width,height)  
                  

                
            
    
    def draw_candle(self,target_surface):
        pygame.draw.rect(target_surface,(255,255,255),self.rect)
   
candle = candlestick(open_x,open_y,width,height,stock_price,open_price,close_price)
wait_candle_open = now + 1000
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
    if now > wait_candle_open:
        open_price = stock_price
        wait_candle_close = now + 1000
        if now > wait_candle_close:
            close_price = stock_price
            candle.draw_candle()
            wait_candle_close = now + 9999999999
            wait_candle_open = now


   
   
    stock_price,change_orders,volume_imbalance = price(open_price,close,change_orders,now,volume_imbalance,stock_price)
    
    if volume_imbalance > 5:
        volume_imbalance = 5
    elif volume_imbalance < -5:
        volume_imbalance = -5




    pygame.display.flip()
    clock.tick(60)