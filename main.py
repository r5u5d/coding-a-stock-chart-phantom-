
#power ups
#make game part so like u have to have x amount of money by this day and make like a play again scren etc
#understand how math works for this 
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
game_bg = pygame.image.load("game_bg.jpeg")
sized_game_bg = pygame.transform.scale(game_bg,(800,600))
change_orders = 0
open_price = 100
tick = 0.01
open_candle = 1000
price_list = []
stock_owned = 0
volume_imbalance = 0
current_high = stock_price
current_low = stock_price
day_counter = 1
req = 9000
print(f"Day 1 has started.")
cash = 10000
autoscroll = False
small_font = pygame.font.Font(None, 12)
big_font = pygame.font.Font(None , 32)
ui_font = pygame.font.Font(None, 24)
hint_font = pygame.font.Font(None, 18)
auto_follow_y = True
bids = []  #buyers best price
wick = []
asks = [] #sellers best price
candles = []
buy_rect = sized_buy_button.get_rect(topleft=(650, 390))
sell_rect = sized_sell_button.get_rect(topleft=(650, 452))
input_box = pygame.Rect(618, 340, 164, 34) 
pygame.mixer.init()
start_sound = pygame.mixer.Sound("the_mountain-cartoon-background-649207.ogg")
game_sound = pygame.mixer.Sound("Tides_of_a_Far_Sun.ogg")
talking_sound = pygame.mixer.Sound("just-sans-talking.ogg")
talking_bg_sound = pygame.mixer.Sound("megalovania.ogg")
animation_finish = pygame.mixer.Sound("freesound_community-game-start-6104.ogg")
start_channel = pygame.mixer.Channel(0)
game_channel = pygame.mixer.Channel(1)
talking_channel = pygame.mixer.Channel(2)
talking_bg_channel = pygame.mixer.Channel(3)
animation_channel = pygame.mixer.Channel(4)
input_text = ""
status_msg = ""
cool_text = "WELCOME TO THE CORPORATE LADDER. > "
cool_text_2 =  "OBJECTIVE: MEET KPIs. > EXIT STRATEGY: $100000."
seen_text = ""
seen_text_2 = ""
show_character = 50
shown_character = -1
shown_character_2 = -36
input_active = False
show_start_screen = True
color_inactive = pygame.Color('gray')
color_active = pygame.Color('white')
def order_book(stock_price, levels: int = 6):
    bids.clear()
    asks.clear()
    base_price = round(stock_price / tick) * tick
    
    for i in range(1, levels + 1):
        bids.append({
            "bid_price": round(base_price - (tick * i), 4),
            "bid_volume": random.randint(10, 120)
        })
        asks.append({
            "ask_price": round(base_price + (tick * i), 4),
            "ask_volume": random.randint(10, 120)
        })
impact_strength = 0.005
volatility = 0.009
def price(change_orders, now, volume_imbalance, stock_price,impact_strength,volatility):
    if now > change_orders:
        order_book(stock_price)
        events = random.randint(1,100)
        if events >= 1 and events <= 10:
            asks[0]['ask_volume'] += 1000
        elif events == 100:
            bids[0]['bid_volume'] += 10000
        bid_vol = sum(b['bid_volume'] for b in bids)
        ask_vol = sum(a['ask_volume'] for a in asks)
        total_vol = abs(bid_vol) + abs(ask_vol)
        current_imbalance = (bid_vol - ask_vol) / total_vol if total_vol > 0 else 0
        volume_imbalance = (volume_imbalance * 0.6) + (current_imbalance * 0.4)
        imbalance_return = volume_imbalance * impact_strength
        noise_return = random.gauss(0, volatility)
        stock_price *= (1 + imbalance_return + noise_return)
        stock_price += random.uniform(-0.01,0.011)
        
        
        change_orders = now + 200

    return stock_price, change_orders, volume_imbalance
candle_x = 0
candle_y = 0
open_x = 0
high_y = 0
low_y = 0
class candlestick():
    def __init__(self,open_price,close_price,candle_x,current_high,current_low,candle_y,open_x,volume,high_y,low_y):
        open_x = 20 + candle_x
        width = 16
        open_y = 300 - (max(open_price, close_price) - 100) * 20 + candle_y
        height = max(6, abs(close_price - open_price) * 20)
        self.rect = pygame.Rect(open_x,open_y,width,height) 
        self.close_price = close_price
        self.open_price = open_price
        self.high_y = 300 - (current_high - 100) * 20 + candle_y
        self.low_y = 300 - (current_low - 100) * 20 + candle_y
        self.volume = volume
    def draw_candle(self,target_surface):
        if self.close_price >= self.open_price:
            pygame.draw.line(target_surface,(0,255,0),(self.rect.x + self.rect.width//2,self.high_y),(self.rect.x + self.rect.width//2,self.low_y),2)
            pygame.draw.rect(target_surface,(0,255,0),self.rect)
        else:
            pygame.draw.line(target_surface,(255,0,0),(self.rect.x + self.rect.width//2,self.high_y),(self.rect.x + self.rect.width//2,self.low_y),2)
            pygame.draw.rect(target_surface,(255,0,0),self.rect)
        target_surface.blit(small_font.render(f"{self.close_price:.2f}", True, (255, 255, 255)), (self.rect.x, self.high_y - 16)) 
        
        vol_height = min(95,max(2, self.volume / 25))
        vol_rect = pygame.Rect(self.rect.x, 570 - vol_height, self.rect.width, vol_height)
        pygame.draw.rect(target_surface, (90, 110, 130), vol_rect)
show_animation = False
order_book(stock_price)
next_music = True
start_channel.play(start_sound,loops=-1)
while running:
    now = pygame.time.get_ticks()
    if show_start_screen == True:
        screen.fill((0,0,0))
        screen.blit(sized_bg, (0, 0))
        screen.blit(big_font.render("Welcome to the Stock Market Simulator!", True, (255, 255, 255)), (50, 100))
        screen.blit(big_font.render("Click the start button to start.", True, (255, 255, 255)), (100, 250))
        screen.blit(sized_start_button, (300, 450))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if sized_start_button.get_rect(topleft=(300, 450)).collidepoint(event.pos):
                    show_animation = True
                    show_start_screen = False
                    start_channel.pause()
                    talking_channel.play(talking_sound,loops=-1)
                    talking_bg_channel.play(talking_bg_sound, loops=-1)
        
    elif show_animation == True:
        screen.fill((0,0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if sized_start_button.get_rect(topleft=(300, 450)).collidepoint(event.pos):
                    volume_timer = now
                    day_timer = now 
                    talking_channel.pause()
                    talking_bg_channel.pause()
                    animation_channel.play(animation_finish, loops=0)
                    game_channel.play(game_sound, loops=-1,fade_ms=5000)
                    game_sound.set_volume(0.4)
                    next_candle_close = now + 1000
                    show_start_screen = False
                    show_animation = False 
        if show_character < now:
            shown_character += 1
            shown_character_2 +=1
            if len(seen_text) != len(cool_text):
                seen_text += cool_text[shown_character]
                screen.blit(big_font.render(f"{seen_text}", True, (255, 255, 255)), (150,200))
                show_character = now + 50
            else:
                if len(seen_text_2) != len(cool_text_2):
                    seen_text_2 += cool_text_2[shown_character_2]
                    screen.blit(big_font.render(f"{seen_text}", True, (255, 255, 255)), (150,200))
                    screen.blit(big_font.render(f"{seen_text_2}", True, (255, 255, 255)), (150,245))
                    show_character = now + 50
                else: 
                    talking_channel.pause()
                    screen.blit(sized_start_button, (300, 450))
                    screen.blit(big_font.render(f"{seen_text}", True, (255, 255, 255)), (150,200))
                    screen.blit(big_font.render(f"{seen_text_2}", True, (255, 255, 255)), (150,245))
                    screen.blit(big_font.render(f"Click start to enter", True,(255, 255, 255)), (150,280))
              
    else:
        screen.fill((0,0,0))
        screen.blit(sized_game_bg,(0,0))
        stock_price = max(0.01, stock_price)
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
                    if sizing == 0:
                        status_msg = f"Enter at least 1 share!"
                    elif sizing > 0 and total_cost <= cash:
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
                        auto_follow_y = False
                        for c in candles:
                            c.rect.y -= 30
                            c.high_y -= 30
                            c.low_y -= 30
                        candle_y -= 30
                    if event.key == pygame.K_DOWN:
                        auto_follow_y = False
                        for c in candles:
                            c.rect.y += 30
                            c.high_y += 30
                            c.low_y += 30
                        candle_y += 30
                    if event.key == pygame.K_SPACE:
                        auto_follow_y = True
                        target_y = (stock_price - 100) * 20
                        shift_y = round(target_y - candle_y)
                        for c in candles:
                            c.rect.y += shift_y
                            c.high_y += shift_y
                            c.low_y += shift_y
                            c.rect.x -= candle_x - 150
                        candle_x = 150
                        candle_y = target_y
                        
        if auto_follow_y == True:
            current_y = 300 - (stock_price - 100) * 20 + candle_y
            if current_y < 80 or current_y >= 450:
                target_y = (stock_price - 100) * 20
                shift_y = round(target_y - candle_y)
                for c in candles:
                    c.rect.y += shift_y
                    c.high_y += shift_y
                    c.low_y += shift_y
                candle_y = target_y
        
        too_far = 300 - (stock_price - 100) * 20 + candle_y
        if too_far < -50 or too_far > 650:
            screen.blit(big_font.render("Too far off screen — press SPACE to recenter", True, (255, 255, 255)), (25, 300))

        if now >= next_candle_close:
            close_price = stock_price
            candles.append(candlestick(open_price,close_price,candle_x,current_high,current_low,candle_y,open_x,volume,high_y,low_y))
            price_list.append(stock_price)
            candle_x += 22
            open_price = close_price
            current_high = stock_price
            current_low = stock_price
            volume = 0
            next_candle_close = now + 1000
        else:
            live_candle = candlestick(open_price, stock_price, candle_x, current_high, current_low, candle_y,open_x,volume,high_y,low_y)
            live_candle.draw_candle(target_surface=screen)

        if now >= day_timer + 40000:  
            day_counter += 1
            print(f"Day {day_counter} has started.")
            day_timer = now
       
        
        for c in candles:
            c.draw_candle(target_surface=screen)
        if candle_x >= len(candles) * 22 + 700 and autoscroll == True:
            for c in candles:
                c.rect.x -= 22
            candle_x -= 22
        elif candle_x >= 520:
            for c in candles:
                c.rect.x -= 22
            candle_x -= 22
        elif candle_x <= 0:
            for c in candles:
                c.rect.x += 22
            candle_x += 22
        
       
        stock_price,change_orders,volume_imbalance = price(change_orders,now,volume_imbalance,stock_price,impact_strength,volatility)
        net_worth = cash + stock_price*stock_owned
        screen.blit(ui_font.render(f"your net worth is ${net_worth:.2f}", True, (255, 255, 255)), (600,300) )
        screen.blit(ui_font.render(f"Day: {day_counter}", True, (180, 195, 210)), (616, 18))
        screen.blit(big_font.render(f"${stock_price:.2f}", True, (255, 255, 255)), (616, 46))
        screen.blit(hint_font.render(f"Best Bid: {bids[0]['bid_price']:.2f} ({bids[0]['bid_volume']})", True, (80, 220, 120)), (616, 86))
        screen.blit(hint_font.render(f"Best Ask: {asks[0]['ask_price']:.2f} ({asks[0]['ask_volume']})", True, (235, 85, 85)), (616, 108))
        screen.blit(hint_font.render("Arrow keys: Pan chart  |  Space: Reset view  |  Esc: Quit", True, (130, 145, 165)), (14, 578))
        screen.blit(ui_font.render(f"Cash: ${cash:,.2f}", True, (255, 255, 255)), (616, 146))
        screen.blit(ui_font.render(f"Shares: {stock_owned}", True, (255, 255, 255)), (616, 174))
        screen.blit(sized_buy_button, buy_rect)
        screen.blit(sized_sell_button, sell_rect)

        color = color_active if input_active else color_inactive
        pygame.draw.rect(screen, (30, 30, 30), input_box)     
        pygame.draw.rect(screen, color, input_box, 2)        

        if input_text:
            txt_surface = ui_font.render(input_text, True, (255, 255, 255))
        else:
            txt_surface = ui_font.render("Shares (1)", True, (120, 120, 120))
        screen.blit(txt_surface, (input_box.x + 8, input_box.y + 8))

        if status_msg:
            screen.blit(big_font.render(status_msg, True, (255, 255, 0)), (608, 525))
        if now >= volume_timer + 100:
            volume += abs(bids[0]['bid_volume'] + asks[0]['ask_volume'])
            volume_timer = now

    pygame.display.flip()
    clock.tick(60)