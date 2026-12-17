# تم تصميم اللعبة واعدادها وبرمجتها من قبل الطلاب :
# 1. ( سيف الدين خالد عيسى الجواسره 183389 )
#2. ( باسل عدنان محمد مياس 182592 )
#3. ( تالا سليمان علي بني خالد 181765 )

# مكتبات اللعبة
import pygame
from sys import exit
import random

pygame.init()

# شغّل موسيقى الخلفية وخليها تضل شغالة عالدوام
pygame.mixer.music.load("assets/background.mp3")
pygame.mixer.music.play(-1)

# إعدادات اللعبة الأساسية
pygame.display.set_caption("Wing Jump")  # اسم اللعبة
pygame.display.set_icon(pygame.image.load("assets/icon.png"))  # الأيقونة

clock = pygame.time.Clock()

# متغيرات عشان نتابع حالة اللعبة
game_started = False
game_time = 0
paused_time = 0

# حجم نافذة اللعبة
win_height = 720
win_width = 551
window = pygame.display.set_mode((win_width, win_height))

# تحميل الصور اللي بدنا نستخدمها
bird_images = [pygame.image.load("assets/bird_down.png"),
               pygame.image.load("assets/bird_mid.png"),
               pygame.image.load("assets/bird_up.png")]
skyline_image = pygame.image.load("assets/background.png")
ground_image = pygame.image.load("assets/ground.png")
top_pipe_image = pygame.image.load("assets/pipe_top.png")
bottom_pipe_image = pygame.image.load("assets/pipe_bottom.png")
game_over_image = pygame.image.load("assets/game_over.png")
start_image = pygame.image.load("assets/start.png")

# متغيرات اللعبة
scroll_speed = 1  # سرعة الحركة الجانبية
bird_start_position = (100, 250)
score = 0
level = 1
last_level_up_score = 0  # آخر مرة رفعنا فيها اللفل
font = pygame.font.SysFont('Segoe', 26)
game_stopped = True  # اللعبة لسه مش شغالة
lives = 3  # عدد الأرواح (العداد يبدأ من 3)


# كلاس الطير، بتحكم فيه بكل إشي: شكله، حركته، طلعاته
class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = bird_images[0]
        self.rect = self.image.get_rect()
        self.rect.center = bird_start_position
        self.image_index = 0
        self.vel = 0
        self.flap = False
        self.alive = True

    def update(self, user_input):
        # حركة أجنحة الطير (الأنيميشن)
        if self.alive:
            self.image_index += 1
        if self.image_index >= 30:
            self.image_index = 0
        self.image = bird_images[self.image_index // 10]

        # الجاذبية، بتخلي الطير ينزل شوي شوي
        self.vel += 0.5
        if self.vel > 7:
            self.vel = 7
        if self.rect.y < 500:
            self.rect.y += int(self.vel)

        if self.vel == 0:
            self.flap = False

        # لِف الطير حسب اتجاهه (زاوية)
        self.image = pygame.transform.rotate(self.image, self.vel * -7)

        # إذا اللاعب كبس سبيس، الطير بطلع لفوق
        if user_input[pygame.K_SPACE] and not self.flap and self.rect.y > 0 and self.alive:
            self.flap = True
            self.vel = -7


# كلاس الأنابيب (الأعداء تبعون اللعبة)
class Pipe(pygame.sprite.Sprite):
    def __init__(self, x, y, image, pipe_type):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x, self.rect.y = x, y
        self.enter, self.exit, self.passed = False, False, False
        self.pipe_type = pipe_type

    def update(self):
        global score, level, last_level_up_score

        # كل شوي بتحرك لليسار
        self.rect.x -= scroll_speed
        if self.rect.x <= -win_width:
            self.kill()  # امسح الأنبوب إذا طلع برا الشاشة

        # حساب النقاط واللفل
        if self.pipe_type == 'bottom':
            if bird_start_position[0] > self.rect.topleft[0] and not self.passed:
                self.enter = True
            if bird_start_position[0] > self.rect.topright[0] and not self.passed:
                self.exit = True
            if self.enter and self.exit and not self.passed:
                self.passed = True
                score += 1  # زد النقطة

                # كل 5 نقاط، زد اللفل
                if score % 5 == 0 and score != last_level_up_score:
                    level += 1
                    last_level_up_score = score


# الأرض اللي بتمشي
class Ground(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = ground_image
        self.rect = self.image.get_rect()
        self.rect.x, self.rect.y = x, y

    def update(self):
        self.rect.x -= scroll_speed
        if self.rect.x <= -win_width:
            self.kill()


# دالة تطلع من اللعبة إذا كبس X
def quit_game():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()


# الدالة الرئيسية اللي بتشغل اللعبة
def main():
    global score, level, game_started, game_time, paused_time, last_level_up_score, lives

    # جهز الطير
    bird = pygame.sprite.GroupSingle()
    bird.add(Bird())

    # الأنابيب
    pipe_timer = 0
    pipes = pygame.sprite.Group()

    # الأرض
    x_pos_ground, y_pos_ground = 0, 520
    ground = pygame.sprite.Group()
    ground.add(Ground(x_pos_ground, y_pos_ground))

    # أول ما تبدأ اللعبة نحسب الوقت
    if not game_started:
        game_time = 0
        paused_time = pygame.time.get_ticks()
        game_started = True

    run = True
    while run:
        if bird.sprite.alive:
            game_time = (pygame.time.get_ticks() - paused_time) // 1000

        quit_game()
        window.fill((0, 0, 0))
        user_input = pygame.key.get_pressed()
        window.blit(skyline_image, (0, 0))

        if len(ground) <= 2:
            ground.add(Ground(win_width, y_pos_ground))

        pipes.draw(window)
        ground.draw(window)
        bird.draw(window)

        # عرض النقاط، الوقت، واللفل على الشاشة
        score_text = font.render(f'Score: {score}', True, pygame.Color(255, 255, 255))
        time_text = font.render(f'Time: {game_time}s', True, pygame.Color(255, 255, 255))
        level_text = font.render(f'Level: {level}', True, pygame.Color(255, 255, 255))
        lives_text = font.render(f'Lives: {lives}', True, pygame.Color(255, 255, 255))
        window.blit(score_text, (20, 20))
        window.blit(time_text, (20, 50))
        window.blit(level_text, (20, 80))
        window.blit(lives_text, (20, 110))

        if bird.sprite.alive:
            pipes.update()
            ground.update()
        bird.update(user_input)

        # إذا صدم الطير في أنبوب أو الأرض
        collided_pipes = pygame.sprite.spritecollide(bird.sprite, pipes, False)
        if collided_pipes or pygame.sprite.spritecollide(bird.sprite, ground, False):
            if collided_pipes:
                for pipe in collided_pipes:
                    pipes.remove(pipe)  # إحذف الأنبوب اللي خبط فيه الطير

            if lives > 0:
                lives -= 1  # نقص حياة
                # نكمل من نفس المكان بدون أي إعادة

            if lives <= 0:
                bird.sprite.alive = False
                window.blit(game_over_image, (win_width // 2 - game_over_image.get_width() // 2,
                                              win_height // 2 - game_over_image.get_height() // 2))
                restart_text = font.render('Press "R" to Restart', True, pygame.Color(255, 0, 0))
                window.blit(restart_text, (win_width // 2 - restart_text.get_width() // 2, win_height // 2 + 100))

                if user_input[pygame.K_r]:
                    score = 0
                    level = 1
                    last_level_up_score = 0
                    lives = 3
                    game_started = False
                    paused_time = 0
                    break

        # توليد أنابيب جديدة كل فترة
        if pipe_timer <= 0 and bird.sprite.alive:
            x_top = x_bottom = 550
            y_top = random.randint(-600, -480)
            y_bottom = y_top + random.randint(90, 130) + bottom_pipe_image.get_height()
            pipes.add(Pipe(x_top, y_top, top_pipe_image, 'top'))
            pipes.add(Pipe(x_bottom, y_bottom, bottom_pipe_image, 'bottom'))
            pipe_timer = random.randint(180, 250)
        pipe_timer -= 1

        clock.tick(60)
        pygame.display.update()


# القائمة الرئيسية - أول ما تفتح اللعبة
def menu():
    global game_stopped

    while game_stopped:
        quit_game()

        window.fill((0, 0, 0))
        window.blit(skyline_image, (0, 0))
        window.blit(ground_image, Ground(0, 520))
        window.blit(bird_images[0], (100, 250))
        window.blit(start_image, (win_width // 2 - start_image.get_width() // 2,
                                  win_height // 2 - start_image.get_height() // 2))

        user_input = pygame.key.get_pressed()
        if user_input[pygame.K_SPACE]:
            main()

        pygame.display.update()


menu()