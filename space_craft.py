import arcade
import random
import time
import math

# --- ثابت‌ها ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
WIN_SCORE = 10
# تعریف متغیر گلوبال start_time قبل از شروع بازی برای استفاده در منطق شلیک
global start_time
start_time = time.time()




class Bullet(arcade.Sprite):
    def __init__(self,angle):
        super().__init__(":resources:images/space_shooter/laserRed01.png")
        self.width=10
        self.height=60
        self.center_x=SCREEN_WIDTH//2
        self.center_y=50
        self.speed=20
        self.angle=angle
        self.scend=1
        self.is_moving=False
    def move(self):
        if self.is_moving==True:
                    # if time.time()-start_time>self.scend>1:
                        randian=math.radians(self.angle)
                        cx=self.speed*math.sin(randian)
                        cy=self.speed*math.cos(randian)
                        self.center_x -= cx
                        self.center_y += cy
          
            
# --- کلاس Space_craft ---
class Space_craft(arcade.Sprite):
    def __init__(self):
        super().__init__(":resources:images/space_shooter/playerShip3_orange.png")
        self.width = 80
        self.height = 80
        self.center_x = SCREEN_WIDTH // 2
        self.center_y = 50
        self.speed = 2
        self.angle = 0 # 0 درجه به سمت بالا
        self.change_angle = 0
        self.score = 0
        self.jon = 100 # جان
        self.shoted_bullet = [] # احتمالاً برای محدود کردن تعداد شلیک‌ها در نظر گرفته شده
        self.bullets = arcade.SpriteList() # استفاده از SpriteList برای مدیریت بهتر
        self.supperbullet = [] # شمارنده ضربات به باس نهایی
        self.last_fire_time = 0.0 # زمان آخرین شلیک

    def update(self):
        """ به جای move، از update برای منطق کلی استفاده شد """
        # حرکت چرخشی فضاپیما
        self.angle += self.change_angle * self.speed
        
        # محدود کردن زاویه بین -90 تا 90 درجه
        if self.angle > 90:
            self.angle = 90
            self.change_angle = 0
        if self.angle < -90:
            self.angle = -90
            self.change_angle = 0
            
        # بروزرسانی زاویه گلوله آماده شلیک
        # تنها در صورتی که لیست گلوله‌ها خالی نباشد و آخرین گلوله در حال حرکت نباشد
        if self.bullets and not self.bullets[-1].is_moving:
            self.bullets[-1].angle = self.angle
            # همچنین موقعیت آخرین گلوله را با فضاپیما هماهنگ نگه می‌داریم
            self.bullets[-1].center_x = self.center_x
            self.bullets[-1].center_y = self.center_y
        
    def fire(self):
        current_time = time.time()
        # کنترل نرخ شلیک (Delay)
        if current_time - self.last_fire_time >= 0.3: # نرخ شلیک 0.3 ثانیه
            if self.bullets:
                # اگر گلوله آماده شلیک وجود دارد
                bullet = self.bullets.pop() # گلوله آماده را بردار
                bullet.is_moving = True
                self.bullets.append(bullet) # گلوله شلیک شده را اضافه کن (اختیاری: برای نگهداری گلوله‌های شلیک شده)
                
                # برای اطمینان از اینکه گلوله بعدی آماده است
                self.bullets.append(Bullet(self.angle))
            else:
                # اگر لیست خالی است، یک گلوله ایجاد و شلیک کن
                self.bullets.append(Bullet(self.angle))
                self.bullets[-1].is_moving = True
                # بلافاصله گلوله بعدی را آماده کن
                self.bullets.append(Bullet(self.angle)) 
            
            laser_sound = arcade.load_sound(":resources:sounds/laser3.wav")
            arcade.play_sound(laser_sound)
            self.last_fire_time = current_time

    def make_bullet(self):
        """ این متد دیگر مورد نیاز نیست زیرا منطق آماده‌سازی در fire و update انجام می‌شود """
        pass

# --- کلاس Enemy ---
class Enemy(arcade.Sprite):
    def __init__(self):
        super().__init__(":resources:images/animated_characters/zombie/zombie_fall.png")
        self.width = 80
        self.height = 100
        self.center_x = random.randint(50, SCREEN_WIDTH - 50)
        self.center_y = SCREEN_HEIGHT + random.randint(50, 200)
        self.speed = 2
        self.time = time.time() # زمان تولید

    def update(self):
        """ منطق حرکت دشمن را در متد update قرار دادیم """
        self.center_y -= self.speed
        
    def move2(self):
        """ حرکت پیچیده دشمن (اختیاری) """
        self.center_y -= self.speed
        # منطق حرکت زیگزاگی شما کمی پیچیده و غیرشهودی بود، اما آن را حفظ می‌کنم:
        if 500 < self.center_y < 600:
            self.center_x += 1
        elif 400 < self.center_y <= 500:
            self.center_x -= 1
        elif 300 < self.center_y <= 400:
            self.center_x += 1
        elif 200 < self.center_y <= 300:
            self.center_x -= 1
        elif 100 < self.center_y <= 200:
            self.center_x += 1
        elif 0 < self.center_y <= 100:
            self.center_x -= 1
        

# --- کلاس SuperEnemy (Boss) ---
class SuperEnemy(arcade.Sprite):
    def __init__(self):
        super().__init__(":resources:images/animated_characters/zombie/zombie_jump.png")
        self.width = 80 * 2 # سایز باس را کمی کوچک کردم تا داخل صفحه جا شود
        self.height = 100 * 2
        self.center_x = SCREEN_WIDTH // 2
        self.center_y = SCREEN_HEIGHT + 100
        self.speed = 1 # سرعت باس را کمی کم کردم
        self.max_health = 6
        self.health = self.max_health
        self.win = False # این متغیر در باس استفاده نمی‌شود

    def update(self):
        """ حرکت باس نهایی """
        if self.center_y > SCREEN_HEIGHT - 150: # تا ارتفاع مشخصی پایین می‌آید
            self.center_y -= self.speed
        else:
             # حرکت افقی آهسته
            if self.center_x < 100 or self.center_x > SCREEN_WIDTH - 100:
                 self.speed *= -1
            self.center_x += self.speed / 2

# --- کلاس Game (پنجره اصلی) ---
class Game(arcade.Window):
    def __init__(self, width: int, height: int, title: str):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.BLACK) # پس زمینه سیاه برای فضا
        
        # لیست‌های مدیریت بازی
        self.me = Space_craft()
        self.enemys = arcade.SpriteList()
        self.super_enemy = SuperEnemy()
        self.game_over = False
        
        # تنظیم گلوله اولیه
        self.me.bullets.append(Bullet(self.me.angle))
        
        # تنظیم زمان شلیک اولیه
        self.scend = 1.5 
        global start_time
        start_time = time.time() 
        self.enemy_spawn_timer = time.time()
        
        # موسیقی و صدا
        self.hit_sound = arcade.load_sound(":resources:sounds/hit1.wav")
        self.music = arcade.load_sound(":resources:music/funkyrobot.mp3", streaming=True)
        arcade.play_sound(self.music, volume=0.5, looping=True)


    def on_update(self, delta_time: float):
        if self.game_over:
            return

        # 1. بروزرسانی حرکات
        self.me.update()
        
        # فقط گلوله‌هایی را که در حال حرکت هستند آپدیت کن
        for bullet in self.me.bullets:
            if bullet.is_moving:
                 bullet.move() 

        # 2. منطق ایجاد دشمن
        current_time = time.time()
        spawn_rate = 1.5 - (self.me.score * 0.05) # افزایش سختی با امتیاز
        if spawn_rate < 0.5:
             spawn_rate = 0.5
             
        if current_time - self.enemy_spawn_timer > spawn_rate:
             self.enemys.append(Enemy())
             self.enemy_spawn_timer = current_time

        # 3. حرکت دشمنان و باس
        if self.me.score >= WIN_SCORE and self.super_enemy.health > 0:
            self.super_enemy.update()
            
            # در فاز باس، دشمنان عادی را حذف می‌کنیم تا منابع سیستم آزاد شوند
            for enemy in self.enemys:
                 enemy.remove_from_sprite_lists()
            self.enemys = arcade.SpriteList()
            
        else:
            for enemy in self.enemys:
                 # اگر امتیاز بالا باشد، سرعت دشمنان بیشتر می‌شود
                if self.me.score > WIN_SCORE // 2:
                    enemy.speed = 4
                enemy.update()
                
        # 4. بررسی برخوردها
        self.check_collisions()
        
        # 5. بررسی حذف از صفحه و باخت جان
        for enemy in self.enemys:
            if enemy.center_y < -50:
                enemy.remove_from_sprite_lists()
                self.me.jon -= 1

        for bullet in self.me.bullets:
            if not bullet.is_moving:
                continue
            if bullet.bottom > SCREEN_HEIGHT or bullet.top < 0 or bullet.left < 0 or bullet.right > SCREEN_WIDTH:
                bullet.remove_from_sprite_lists()

        # 6. بررسی وضعیت باخت
        if self.me.jon < 1 or (self.me.score >= WIN_SCORE and self.super_enemy.center_y < self.me.center_y + 100 and self.super_enemy.health > 0):
            self.game_over = True
            
    def check_collisions(self):
        """ منطق برخورد بهینه شده """
        
        # برخورد گلوله‌ها با دشمنان عادی
        if self.me.score < WIN_SCORE:
            for bullet in self.me.bullets:
                if not bullet.is_moving:
                    continue
                hit_list = arcade.check_for_collision_with_list(bullet, self.enemys)
                for enemy in hit_list:
                    enemy.remove_from_sprite_lists()
                    bullet.remove_from_sprite_lists()
                    arcade.play_sound(self.hit_sound)
                    self.me.score += 1
                    break # یک گلوله فقط یک دشمن را می‌زند
        
        # برخورد گلوله‌ها با باس نهایی
        elif self.super_enemy.health > 0:
            for bullet in self.me.bullets:
                if not bullet.is_moving:
                    continue
                if arcade.check_for_collision(self.super_enemy, bullet):
                    bullet.remove_from_sprite_lists()
                    arcade.play_sound(self.hit_sound)
                    self.super_enemy.health -= 1
                    
                    if self.super_enemy.health <= 0:
                         self.super_enemy.remove_from_sprite_lists()
                         self.super_enemy.win = True
                         self.game_over = True
                         
    def on_draw(self):
        arcade.start_render()
        
        # رسم پس‌زمینه
        arcade.draw_lrwh_rectangle_textured(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, 
                                            arcade.load_texture(":resources:images/backgrounds/stars.png"))
        
        # رسم عناصر بازی
        self.me.draw()
        self.me.bullets.draw()
        self.enemys.draw()
        if self.me.score >= WIN_SCORE and self.super_enemy.health > 0:
             self.super_enemy.draw()

        # رسم اطلاعات HUD
        arcade.draw_text(f"SCORE: {self.me.score}", 10, SCREEN_HEIGHT - 30, arcade.color.WHITE, 14)
        arcade.draw_text(f"HEALTH: {self.me.jon}", 10, SCREEN_HEIGHT - 50, arcade.color.RED, 14)

        # رسم وضعیت بازی
        if self.game_over:
            if self.super_enemy.health <= 0 and self.super_enemy.win:
                 arcade.draw_text("YOU WIN!", SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 50, 
                                  arcade.color.GREEN, 40)
            else:
                 arcade.draw_text("GAME OVER", SCREEN_WIDTH // 2 - 120, SCREEN_HEIGHT // 2 + 50, 
                                  arcade.color.RED, 40)
            
            # نمایش جان باس (فقط در فاز باس)
        if self.me.score >= WIN_SCORE and self.super_enemy.health > 0:
            health_percentage = self.super_enemy.health / self.super_enemy.max_health
            width = SCREEN_WIDTH * 0.8 * health_percentage
            arcade.draw_rectangle_filled(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50, SCREEN_WIDTH * 0.8, 15, arcade.color.GRAY)
            arcade.draw_rectangle_filled(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.4) + (width / 2), SCREEN_HEIGHT - 50, 
                                          width, 15, arcade.color.RED)
            arcade.draw_text("BOSS HEALTH", SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT - 40, arcade.color.WHITE, 10)


    def on_key_press(self, symbol: int, modifiers: int):
        if self.game_over:
             return
             
        if symbol == arcade.key.LEFT:
            self.me.change_angle = 1
        elif symbol == arcade.key.RIGHT:
            self.me.change_angle = -1
        elif symbol == arcade.key.SPACE:
            self.me.fire()

    def on_key_release(self, symbol: int, modifiers: int):
        if symbol == arcade.key.LEFT or symbol == arcade.key.RIGHT:
            self.me.change_angle = 0 

# --- اجرای بازی ---
if __name__ == "__main__":
    game = Game(SCREEN_WIDTH, SCREEN_HEIGHT, "Space Craft Shooter")
    arcade.run()
