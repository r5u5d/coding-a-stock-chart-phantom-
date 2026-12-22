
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
buy_button = pygame.image.load("buy_button.png")
sized_buy_button = pygame.transform.scale(buy_button, (100, 50))
sell_button = pygame.image.load("sell_button.png")
sized_sell_button = pygame.transform.scale(sell_button, (100, 50))
start_button = pygame.image.load("start_button.jpeg")
sized_start_button = pygame.transform.scale(start_button, (200, 100))
bg = pygame.image.load("bg_image.jpeg")
sized_bg = pygame.transform.scale(bg, (800, 600))
game_bg = pygame.image.load
change_orders = 0
open_price = 100
tick = 1.0
open_candle = 1000
price_list = []
stock_owned = 0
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
small_font = pygame.font.Font(None, 12)
big_font = pygame.font.Font(None, 32)
bids = []  #buyers best price
wick = []
asks = [] #sellers best price
candles = []
buy_rect = sized_buy_button.get_rect(topleft=(500, 350))
sell_rect = sized_sell_button.get_rect(topleft=(500, 410))
font = pygame.font.Font(None, 32)
input_box = pygame.Rect(500, 300, 140, 36)  
pygame.mixer.init()
pygame.mixer.music.load("the_mountain-cartoon-background-649207.ogg")

input_text = ""
status_msg = ""
input_active = False
show_start_screen = True
color_inactive = pygame.Color('gray')
color_active = pygame.Color('white')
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
        target_surface.blit(small_font.render(f"{self.close_price:.2f}", True, (255, 255, 255)), (self.rect.x, self.high_y - 16)) 
        
        vol_height = max(2, self.volume / 20)
        vol_rect = pygame.Rect(self.rect.x, 580 - vol_height, self.rect.width, vol_height)
        pygame.draw.rect(target_surface, (255, 255, 255), vol_rect)
        
order_book()
next_music = True
pygame.mixer.music.play()
while running:
    if show_start_screen == True:
        screen.fill((0,0,0))
        screen.blit(sized_bg, (0, 0))
        screen.blit(big_font.render("Welcome to the Stock Market Simulator!", True, (255, 255, 255)), (50, 100))
        screen.blit(big_font.render("Click the start button to start.", True, (255, 255, 255)), (100, 250))
        screen.blit(sized_start_button, (300, 450))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if sized_start_button.get_rect(topleft=(300, 450)).collidepoint(event.pos):
                    show_start_screen = False
            
    else:
        while next_music == True:
            pygame.mixer.music.load("the_mountain-beautiful-background-649211.ogg")
            pygame.mixer.music.play(start=1)
            next_music = False
        screen.fill((0,0,0))
        stock_price = max(0.01, stock_price)
        now = pygame.time.get_ticks()
        current_high = max(current_high, stock_price)
        current_low = min(current_low, stock_price)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = event.pos
                if buy_rect.collidepoint(mouse_pos):
                    input_active = False
    
                    sizing = int(input_text) if input_text.isdigit() else 1
                    total_cost = sizing * stock_price
                    if sizing > 0 and total_cost <= cash:
                        cash -= total_cost
                        stock_owned += sizing
                        status_msg = f"Bought {sizing} share(s)"
                    else:
                        status_msg = "Not enough cash!"

                elif sell_rect.collidepoint(mouse_pos):
                    input_active = False
                    sizing = int(input_text) if input_text.isdigit() else 1
                    if 0 < sizing <= stock_owned:
                        cash += sizing * stock_price
                        stock_owned -= sizing
                        status_msg = f"Sold {sizing} share(s)"
                    else:
                        status_msg = "Not enough shares!"
                else:
                    input_active = input_box.collidepoint(mouse_pos)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif input_active:
                    if event.key == pygame.K_BACKSPACE:
                        input_text = input_text[:-1]
                    elif event.unicode.isdigit():
                        input_text += event.unicode
                else:
                    if event.key == pygame.K_ESCAPE:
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
        screen.blit(sized_buy_button, buy_rect)
        screen.blit(sized_sell_button, sell_rect)

        
        screen.blit(big_font.render(f"Shares: {stock_owned}", True, (255, 255, 255)), (100, 170))
        color = color_active if input_active else color_inactive
        pygame.draw.rect(screen, (30, 30, 30), input_box)     
        pygame.draw.rect(screen, color, input_box, 2)        

        if input_text:
            txt_surface = font.render(input_text, True, (255, 255, 255))
        else:
            txt_surface = font.render("Shares (1)", True, (120, 120, 120))
        screen.blit(txt_surface, (input_box.x + 8, input_box.y + 8))

        if status_msg:
            screen.blit(big_font.render(status_msg, True, (255, 255, 0)), (500, 475))




        if now >= volume_timer + 100:
            volume += abs(bids[0]['bid_volume'] + asks[0]['ask_volume'])
            volume_timer = now

        if volume_imbalance > 5:
            volume_imbalance = 5
        elif volume_imbalance < -5:
            volume_imbalance = -5

    pygame.display.flip()
    clock.tick(60)