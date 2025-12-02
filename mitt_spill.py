import pygame
import sys

pygame.init()  # Starter opp alle Pygame-moduler (må til før du bruker Pygame)

screen_width = 800
screen_height = 800
BG_COLOR = (25,25,124)

speed = 5
score = 0

screen = pygame.display.set_mode((screen_width, screen_height))  # Lager Pygame-vinduet med gitt bredde og høyde
pygame.display.set_caption ("Space invaders") 

sprite = pygame.image.load("Ship.png").convert_alpha()  # Laster inn sprite med gjennomsiktighet
sprite = pygame.transform.scale(sprite, (72, 72))  # Endrer størrelsen på sprite til 128x128 piksler
sprite_width = sprite.get_width()   # Henter bredden på sprite
sprite_height = sprite.get_height()  # Henter høyden på sprite

sprite_x = (screen_width // 2) - (sprite_width // 2)  # Plasserer sprite horisontalt midt på skjermen
sprite_y = (screen_height // 2) - (sprite_height // 2) + 230  # Plasserer sprite vertikalt nedenfor midten


# ---------------------- SKUDD ----------------------
bullets = []  #liste som holder alle aktive skudd
bullet_speed = 7 #hvor fort skuddene beveger seg oppover
bullet_width = 5  #bredden på skuddet
bullet_height = 10 #høyden på skuddet
bullet_cooldown = 450  #minimum tid (ms) mellom hvert skudd
last_shot_time = 0  #husker når siste skudd ble skutt

# -----------------------------------------------------
squid_img =pygame.image.load("Squid.png").convert_alpha()
squid_img =pygame.transform.scale(squid_img, (100,100))
crab_img =pygame.image.load("Crab.png").convert_alpha()
crab_img =pygame.transform.scale(crab_img, (100, 100))
octopus_img =pygame.image.load("Octopus.png").convert_alpha()
octopus_img =pygame.transform.scale(octopus_img, (100, 100))

aliens_cols = 11  # Antall kolonner med aliens
aliens_rows = 5   # Antall rader med aliens
start_y = 10      # Startposisjon for øverste rad
start_x = 90      # Startposisjon for venstre kolonne
spacing_x = -10   # Horisontal avstand mellom aliens (negativ pga PNG-padding)
spacing_y = -10   # Vertikal avstand mellom radene
aliens_width = 60 # Bredde som brukes for å plassere alienene (kan justeres)
aliens_height = 60 # Høyde som brukes for å plassere radene
alien_speed = 1
alien_direction = 1
drop_down = 10

# Liste som skal holde alle aliens
aliens = []

# Type av alien for hver rad (øverst til nederst)
alien_types = ["C", "B", "B", "A", "A"]

# Tilordner bilder til hver type alien
alien_images = {
    "A": octopus_img,
    "B": crab_img,
    "C": squid_img
}
# Løkke over alle rader
for row in range(aliens_rows):  # 0 til 4
    alien_type = alien_types[row]  # Hvilken type alien denne raden skal ha
    y = start_y + row * (aliens_height + spacing_y)  # Beregn y-posisjon for raden

    row_offsets = [-8, -2, -2, 0, 0] 

    x = start_x + row_offsets[row]

    


    # Løkke over kolonner
    for col in range(aliens_cols):  # 0 til 10
        # Lag dictionary med info om alien
        alien = {
            "type": alien_type,                  # Alien-type
            "x": x,                              # x-posisjon
            "y": y,                              # y-posisjon
            "image": alien_images[alien_type]    # Bilde som skal tegnes
            
        }
        aliens.append(alien)  # Legg alien til listen

        # Oppdater x-posisjon for neste alien i samme rad
        x += aliens_width + spacing_x
        

clock = pygame.time.Clock() 



for alien in aliens:
    alien["mask"] = pygame.mask.from_surface(alien["image"])




# Spill-løkke
running = True 
while running:
    clock.tick(60) # Max 60 FPS

    font = pygame.font.SysFont ("comicsans", 30, True)
    Text = font.render("score: " +str(score), True, (0,0,0)) 

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        keys = pygame.key.get_pressed() 


    # ------------------ Ship bevegelse ------------------
    # Flytt venstre hvis 'A' eller venstre pil trykkes og sprite ikke går utenfor skjermen
    if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and sprite_x > 0:
        sprite_x -= speed  
    # Flytt høyre hvis 'D' eller høyre pil trykkes og sprite ikke går utenfor skjermen
    if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and sprite_x < screen_width - sprite_width:
        sprite_x += speed  
    
    # ------------------ Skyting ------------------
    if keys[pygame.K_SPACE]:
        current_time = pygame.time.get_ticks()
        if current_time - last_shot_time > bullet_cooldown:
            bullets.append([sprite_x + sprite_width // 2 - bullet_width // 2, sprite_y])
            last_shot_time = current_time
        
    # ------------------ FLYTTE SKUDD ------------------
    for bullet in bullets:
        bullet[1] -= bullet_speed  #flytter hvert skudd oppover (mindre y-verdi)
    
    bullets = [b for b in bullets if b[1] > 0]  #fjerner skudd som har gått utenfor toppen av skjermen
    
    
    # ------------------ Kollisjon ------------------
    

    for bullet in bullets[:]: 
        bullet_surf  = pygame.Surface((bullet_width, bullet_height))
        bullet_surf.fill((255, 255, 255))
        bullet_mask = pygame.mask.from_surface(bullet_surf)

        for alien in aliens[:]:
            offset_x = int(alien["x"] - bullet[0])
            offset_y = int(alien["y"] - bullet[1])

            if bullet_mask.overlap(alien["mask"], (offset_x, offset_y)):
                if alien["type"] == "A":
                 score += 10
                elif alien["type"] == "B":
                 score += 20
                elif alien["type"] == "C":
                 score += 40
                print("Score:", score)  
                bullets.remove(bullet) #fjerner skudd 
                aliens.remove(alien) #fjerner alien 
                
                break
    
    # ------------------ Aliens movement ------------------
   
    # flytt aliens sidelengs
    for alien in aliens:
        alien["x"] += alien_speed * alien_direction

    # sjekk om første og siste alien i lista treffer skjermkanten
    if aliens[0]["x"] <= 0 or aliens[-1]["x"] + aliens_width >= screen_width:
        alien_direction *= -1          #snu retning
        for alien in aliens:
            alien["y"] += drop_down    #flytt grupen ned


    # ------------------ Tegne skjerm ------------------
    screen.fill(BG_COLOR) 
    screen.blit(sprite, (sprite_x, sprite_y))  # #forklaring: tegner Ship

    for bullet in bullets:
        pygame.draw.rect(screen, (255, 255, 255), (bullet[0], bullet[1], bullet_width, bullet_height))
        # #forklaring: tegner hvert skudd som hvitt rektangel

    for alien in aliens:  # Gå gjennom alle aliens i listen
        screen.blit(alien["image"], (alien["x"], alien["y"]))
         # Tegn alienens bilde på skjermen på posisjon (x, y)
   
    screen.blit (Text, (650,10))
    
    pygame.display.flip() #Refresher skjermen

# Avslutt pygame
pygame.quit()
sys.exit() 