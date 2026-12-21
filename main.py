
#buy and sell function

import pygame

volume = 0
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
day_counter = 1
day_timer = now 
print(f"Day 1 has started.")
cash = 10000
autoscroll = False
volume_timer = now
font = pygame.font.Font(None, 12)
big_font = pygame.font.Font(None, 32)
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
            change = mid_price - asks[0]['ask_price'] + volume_imbalance-absorption
            stock_price += change/10
            volume_imbalance += absorption - volume_imbalance/10
        stock_price = random.uniform(-1,1) + stock_price


        change_orders = now + 200
    return stock_price,change_orders,volume_imbalance
   

candle_x = 0
candle_y = 0
open_x = 0
class candlestick():
    def __init__(self,open_price,close_price,candle_x,current_high,current_low,candle_y,open_x,volume):
        open_x = 20 + candle_x
        width = 16
        open_y = 300 - (max(open_price, close_price) - 100) * 12  + candle_y
        height = max(6, abs(close_price - open_price) * 12)
        self.rect = pygame.Rect(open_x,open_y,width,height) 
        self.close_price = close_price
        self.open_price = open_price
        self.high_y = 300 - (current_high - 100) * 12 + candle_y
        self.low_y = 300 - (current_low - 100) * 12 + candle_y
        self.volume = volume

        

               
    def draw_candle(self,target_surface):
        if self.close_price >= self.open_price:
            pygame.draw.line(target_surface,(0,255,0),(self.rect.x + self.rect.width//2,self.high_y),(self.rect.x + self.rect.width//2,self.low_y),2)
            pygame.draw.rect(target_surface,(0,255,0),self.rect)
        else:
            pygame.draw.line(target_surface,(255,0,0),(self.rect.x + self.rect.width//2,self.high_y),(self.rect.x + self.rect.width//2,self.low_y),2)
            pygame.draw.rect(target_surface,(255,0,0),self.rect)
        target_surface.blit(font.render(f"{self.close_price:.2f}", True, (255, 255, 255)), (self.rect.x, self.high_y - 16)) 
        
        vol_height = max(2, self.volume / 20)
        vol_rect = pygame.Rect(self.rect.x, 580 - vol_height, self.rect.width, vol_height)
        pygame.draw.rect(target_surface, (255, 255, 255), vol_rect)
        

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
            if event.key == pygame.K_LEFT:
                for c in candles:
                    c.rect.x -= 88
                candle_x -= 88
            if event.key == pygame.K_RIGHT:
                for c in candles:
                    c.rect.x += 88
                candle_x += 88
            if event.key == pygame.K_UP:
                for c in candles:
                    c.rect.y -= 30
                    c.high_y -= 30
                    c.low_y -= 30
                candle_y -= 30
            if event.key == pygame.K_DOWN:
                for c in candles:
                    c.rect.y += 30
                    c.high_y += 30
                    c.low_y += 30
                candle_y += 30
            if event.key == pygame.K_SPACE:
                for c in candles:
                    c.rect.y -= candle_y
                    c.high_y -= candle_y
                    c.low_y -= candle_y
                    c.rect.x -= candle_x - 50
                candle_x = 50
                candle_y = 0
    
        
    if now >= next_candle_close:
        
        close_price = stock_price
        candles.append(candlestick(open_price,close_price,candle_x,current_high,current_low,candle_y,open_x,volume))
        price_list.append(stock_price)
        candle_x += 22
        open_price = close_price
        current_high = stock_price
        current_low = stock_price
        volume = 0
        next_candle_close = now + 1000
    else:
        live_candle = candlestick(open_price, stock_price, candle_x, current_high, current_low, candle_y,open_x,volume)
        live_candle.draw_candle(target_surface=screen)

    if now >= day_timer + 20000:  
        day_counter += 1
        print(f"Day {day_counter} has started.")
        day_timer = now

    for c in candles:
        c.draw_candle(target_surface=screen)
    if candle_x >= len(candles) * 22 + 700 and autoscroll == True:
        for c in candles:
            c.rect.x -= 22
        candle_x -= 22
    elif candle_x >= 700:
        for c in candles:
            c.rect.x -= 22
        candle_x -= 22
    elif candle_x <= 0:
        for c in candles:
            c.rect.x += 22
        candle_x += 22
    elif candle_y >= 300:
        for c in candles:
            c.rect.y -= 30
            c.high_y -= 30
            c.low_y -= 30
        candle_y -= 30
    elif candle_y <= -300:
        for c in candles:
            c.rect.y += 30
            c.high_y += 30
            c.low_y += 30
        candle_y += 30
    stock_price,change_orders,volume_imbalance = price(change_orders,now,volume_imbalance,stock_price)
    screen.blit(big_font.render(f"Cash: {cash:.2f}", True, (255, 255, 255)), (100, 130))
    screen.blit(big_font.render(f"Stock Price: {stock_price:.2f}", True, (255, 255, 255)), (100, 10))
    screen.blit(big_font.render(f"click arrow keys to move chart, press space to reset", True, (255, 255, 255)), (100, 50))
    screen.blit(big_font.render(f"Day: {day_counter}", True, (255, 255, 255)), (100, 90))
    if now >= volume_timer + 100:
        volume += abs(bids[0]['bid_volume'] + asks[0]['ask_volume'])
        volume_timer = now

    if volume_imbalance > 5:
        volume_imbalance = 5
    elif volume_imbalance < -5:
        volume_imbalance = -5

    pygame.display.flip()
    clock.tick(60)