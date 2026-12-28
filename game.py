import uuid
import random
import json
from plaisio import *

class Game():
    def __init__(self, title):
        self.title = title
    
        self.BG_COLOR_INGAME = (173, 216, 230) # light blue

        # flags
        self.G_STATE = "PREPARING"
        '''
            PREPARING  = LOADING
            MENU       = LOADS TO MAIN MENU
            INGAME     = LOADS TO GAME RUNTIME
            GAMEOVER_1 = PREP GAME OVER
            GAMEOVER_2 = GAME OVER SCENE
            SETTINGS   = DRAW SETTINGS MENU
            ABOUT      = DRAW ABOUT MENU
        '''

        self.G_STATE_MP = False # multiplayer status: True | False
        
        self.G_STATE_CB = False # Callback complete
        self.G_STATE_CB_DEST = "MENU" # Callback destination. this is GAME STATE
        self.G_CALLBACK = print # Callback method. PLACEHOLDER

        self.menu = {
            "PLAY": self.onPlayAct, 
            "2 PLAYER": self.onPlay2PAct,
            #"SETTINGS": self.onSettingAct,
            "ABOUT": self.onAboutAct,
            "SAVE & QUIT": self.onQuitAct
        }
        
        self.data = {}
        self.st_data = {
            "hscore": 0,
            "latest": 0,
            "win_x": 800,
            "win_y": 600
        }
        
        self.score = 0
        self.players = []
        self.falls = []

    def launch(self):
        # den dixnei LOADING edw 
        self.G_STATE = "PREPARING"
        self.G_STATE_CB_DEST = "MENU"
        
        self.load()
        self.win_x = self.data["win_x"]
        self.win_y = self.data["win_y"]
        
        self.screen = anoixe_parathyro(self.win_x, self.win_y, self.title)
        self.clock = pygame.time.Clock()
    
    def create_player(self, name, keyc = None, color = GKRI, x = None, y = None):
        p = Player(self, name, keyc, color, x, y)
        self.players.append(p)
        return p

    def delete_player(self, player):
        self.players.remove(player) # kapou edw ksodepsa giro sto 15alepto na prospathw na kanw use to .pop(), eixa ksexasei oti iparxei to .remove()
    
    def load(self):
        try:
            with open('save.json', 'r') as f:
                self.data = json.load(f)
                self.G_STATE_CB = True
                self.G_CALLBACK = None
        except:
            with open('save.json', 'w') as f:
                json.dump(self.st_data, f, indent=4)
                self.data = self.st_data # its the default soooo
                
        self.G_STATE_CB = True
        self.G_CALLBACK = None

    def save(self):
        with open('save.json', 'w') as f:
            #print(self.data)
            json.dump(self.data, f, indent=4)

        self.G_STATE_CB = True
        self.G_CALLBACK = None
        
            
    def draw_world(self, rate = 100):
        self.screen.fill(self.BG_COLOR_INGAME)
        pygame.draw.line(self.screen, PRASINO, (0, self.win_y), (self.win_x, self.win_y), 10)  # grass
        #pygame.draw.circle(self.screen, YELLOW, (self.win_y - 0, 0 + 10), 45)  # sun .. obj den einai sosta in place alla idfc. if it works don't touch it
        self.place_fallobjs(rate)
        self.draw_fallobjs()
        
    def draw_menu(self):
        self.screen.fill(GKRI)
        rect = pygame.Rect(self.win_x//2, (self.win_y//2)-((self.win_y//2)/1.4), 0, 0)
        font = pygame.font.SysFont("Calibri Bold", 78).render(self.title, True, MAVRO)
        font2 = pygame.font.SysFont("Comic Sans", 24).render("High Score: " + str(self.data["hscore"]), True, MAVRO)
        font3 = pygame.font.SysFont("Comic Sans", 24).render("Current Score: " + str(self.data["latest"]), True, MAVRO)
        
        txt = font.get_rect()
        txt2 = font2.get_rect()
        txt3 = font3.get_rect()
        
        txt.midbottom = rect.center
        txt2.midtop = (rect.x, rect.midbottom[1]+10) #rect.midbottom
        txt3.midtop = txt2.midbottom
        
        self.screen.blit(font, txt)
        self.screen.blit(font2, txt2)
        self.screen.blit(font3, txt3)
                
        
    def draw_about(self):
        self.screen.fill(GKRI)
        rect = pygame.Rect(self.win_x//2, (self.win_y//2)-100, 0, 0)
        font = pygame.font.SysFont("Calibri Bold", 78).render(self.title, True, MAVRO)
        font2 = pygame.font.SysFont("Comic Sans", 24).render("Aplo python paixnidi", True, MAVRO)

        txt = font.get_rect()
        txt2 = font2.get_rect()
        txt.midbottom = rect.center
        txt2.midtop = rect.midbottom
        
        rect = pygame.Rect((self.win_x//2)-100, self.win_y-180, 200, 60)

        if rect.collidepoint(pontiki()):
            if klik():
                self.G_STATE = "MENU"
            else:
                pygame.draw.rect(self.screen, LEFKO, rect)
        else:
            pygame.draw.rect(self.screen, KITRINO, rect)

        font3 = pygame.font.SysFont("Comic Sans", 28).render("BACK", True, MAVRO)
        txt3 = font3.get_rect()
        txt3.center = rect.center
        
        self.screen.blit(font, txt)
        self.screen.blit(font2, txt2)
        self.screen.blit(font3, txt3)
        
    def draw_settings(self):
        self.screen.fill(GKRI)
        rect = pygame.Rect(self.win_x//2, (self.win_y//2)-100, 0, 0)
        font = pygame.font.SysFont("Calibri Bold", 78).render("Settings", True, MAVRO)

        txt = font.get_rect()

        txt.midbottom = rect.center

        rect = pygame.Rect((self.win_x//2)-100, self.win_y-180, 200, 60)

        if rect.collidepoint(pontiki()):
            if klik():
                self.G_STATE = "MENU"
            else:
                pygame.draw.rect(self.screen, LEFKO, rect)
        else:
            pygame.draw.rect(self.screen, KITRINO, rect)

        font3back = pygame.font.SysFont("Comic Sans", 28).render("BACK", True, MAVRO)
        txt3back = font3back.get_rect()
        txt3back.center = rect.center
        
        self.screen.blit(font, txt)
        self.screen.blit(font3back, txt3back)

        
    def draw_ingameui(self):
        if len(self.players) == 0:
            return

        font = pygame.font.SysFont("Arial", 30)

        if self.G_STATE_MP:
            # plr 1
            lvs = font.render(self.players[0].lives_remstr(), True, self.players[0].color)
            pts = font.render(str(self.players[0].points), True, self.players[0].color)
            lvs_rct = lvs.get_rect(topleft=(0, 0))
            pts_rct = pts.get_rect(topleft=lvs_rct.bottomleft)
            self.screen.blit(lvs, lvs_rct)
            self.screen.blit(pts, pts_rct)

            # plr 2
            lvs = font.render(self.players[1].lives_remstr(), True, self.players[1].color)
            pts = font.render(str(self.players[1].points), True, self.players[1].color)
            lvs_rct = lvs.get_rect(topright=(self.win_x, 0))
            pts_rct = pts.get_rect(topright=lvs_rct.bottomright)
            self.screen.blit(lvs, lvs_rct)
            self.screen.blit(pts, pts_rct)
                
        else:
            lvs = font.render(self.players[0].lives_remstr(), True, self.players[0].color)
            pts = font.render(str(self.players[0].points), True, self.players[0].color)
            lvs_rct = lvs.get_rect(topleft=(0, 0))
            pts_rct = pts.get_rect(topleft=lvs_rct.bottomleft)
            self.screen.blit(lvs, lvs_rct)
            self.screen.blit(pts, pts_rct)

    def place_fallobjs(self, rate):
        #print(len(self.falls))
        if not len(self.falls) > 200 if rate == 100 else 1000: # math not worky but idgaf
            if random.randint(0, rate) < random.randint(10, 20):
                typec = random.randint(0, 1000)
                tp = 0
                if typec > 970:
                    tp = 1 # heal
                elif typec > 400 and typec < 970:
                    tp = 2 # point
                else: # 
                    tp = 0
                self.falls.append(FallObj(self, random.randint(5, self.win_x-10), 0, 10, tp))
        
    def draw_fallobjs(self):
        for obj in self.falls:
            obj.move()
            obj.draw()
            if obj.y > self.win_y:
                self.falls.remove(obj)
            
    # buttons
    def onPlayAct(self):
        self.create_player("Player 1", {
            "up": pygame.K_w,
            "left": pygame.K_a,
            "right": pygame.K_d
        }, MPLE)
        self.G_STATE = "INGAME" # // 🙏🙏 

    def onPlay2PAct(self):
        self.create_player("Player 1", {
            "up": pygame.K_w,
            "left": pygame.K_a,
            "right": pygame.K_d

        }, MPLE, (self.win_x / 2)/1.40, self.win_y - 12) # variomoun na kanw math
        
        self.create_player("Player 2", {
            "up": pygame.K_UP,
            "left": pygame.K_LEFT,
            "right": pygame.K_RIGHT

        }, KOKKINO, (self.win_x / 2)*1.20, self.win_y - 12)  # variomoun na kanw math x2

        self.G_STATE = "INGAME" # // 🙏🙏  x2
        self.G_STATE_MP = True

    def onQuitAct(self):
        self.G_STATE = "PREPARING"
        self.G_STATE_CB = False
        self.save()
        return "QUIT"    

    def onSettingAct(self):
        self.G_STATE = "SETTINGS"

    def onAboutAct(self):
        self.G_STATE = "ABOUT"

    def runtime(self):
        while trexei():
            self.clock.tick(60)

            match self.G_STATE:
                case "MENU":
                    self.draw_menu()
                    sp = 0
       
                    for k in self.menu:
                        rect = pygame.Rect((self.win_x/2)-100, 190+sp, 200, 60)

                        if rect.collidepoint(pontiki()):
                             if klik():
                                if self.menu[k]() == "QUIT":
                                    return pygame.quit() # nothing to return but fewer lines :)
                             else:
                                pygame.draw.rect(self.screen, LEFKO, rect)
                        else:
                            pygame.draw.rect(self.screen, KITRINO, rect)

                        font = pygame.font.SysFont("Comic Sans", 28).render(k, True, MAVRO)
                        txt = font.get_rect()
                        txt.center = rect.center
                       
                        self.screen.blit(font, txt)

                        sp += 90

                case "INGAME":
                    self.draw_world()
                    for p in self.players:
                        if not p.isPAlive():
                            continue
                        else:
                            p.draw() 
                            p.move()
                        if p.fwa > 0:
                            p.fwa -= 1
                        elif p.fwa == 0:
                            p.drawPlayer = True
                        
                        if not p.isPAlive():
                            continue
                        for obj in self.falls:
                            if obj.obj.collidepoint(p.x+5, p.y):
                                self.falls.remove(obj)
                                if obj.type == 0:
                                    p.hurt()
                                elif obj.type == 1:
                                    p.heal()
                                elif obj.type == 2:
                                    p.padd()
                                
                    self.draw_ingameui()
                    
                    if not self.players[0].isPAlive():
                        if self.G_STATE_MP:
                            if not self.players[1].isPAlive():
                                self.G_STATE = "GAMEOVER_1"
                        else:
                            self.G_STATE = "GAMEOVER_1"
                        
                case "GAMEOVER_1": #TODO: combine GAMEOVER_1 & GAMEOVER_2?
                    for p in self.players:
                        self.score += p.points
                        
                    self.players.clear()
                    #self.falls.clear()
                    self.G_STATE_MP = False
                    self.G_STATE = "GAMEOVER_2"
                
                case "GAMEOVER_2":
                    # m aresei na mhn kanei redraw to background gia na vlepei o player pos pethane sooo
                    self.draw_world(9)
                    rect = pygame.Rect(self.win_x//2, self.win_y//2, 0, 0)
                    font = pygame.font.SysFont("Comic Sans", 48).render("GAME OVER", True, MAVRO)
                    font2 = pygame.font.SysFont("Comic Sans", 24).render("press SPACE to return to the menu", True, MAVRO)
                    txt = font.get_rect()
                    txt2 = font2.get_rect()
                    txt.midbottom = rect.center
                    txt2.midtop = rect.center
                    
                    self.screen.blit(font, txt)
                    self.screen.blit(font2, txt2)
                    
                    if molis_patithike(pygame.K_SPACE):
                        if self.score > self.data["hscore"]:
                            self.data["hscore"] = self.score
                        self.data["latest"] = self.score
                        self.G_STATE = "MENU"
                        self.falls.clear()
                   
                case "PREPARING":
                    if self.G_STATE_CB == True:
                        #print(self.G_CALLBACK, "DEST:", self.G_STATE_CB_DEST, "STATE:", self.G_STATE)
                        self.G_STATE = self.G_STATE_CB_DEST
                        if self.G_CALLBACK is not None:
                            self.G_CALLBACK()
                    else:    
                        self.screen.fill(GKRI)
                        rect = pygame.Rect(self.win_x//2, self.win_y//2, 0, 0)
                        font = pygame.font.SysFont("Comic Sans", 52).render("LOADING", True, MAVRO)
                        txt = font.get_rect()
                        txt.midbottom = rect.center
                        self.screen.blit(font, txt)
                
                case "SETTINGS":
                    self.draw_settings()
                
                case "ABOUT":
                    self.draw_about()
                    
# 0 = default damage obj
# 1 = heal obj
# 2 = + 1 point obj
class FallObj():
    def __init__(self, root, x, y, rad, type = 0):
        self.root = root
        self.x = x
        self.y = y
        self.rad = rad
        self.type = type
        self.color = MAVRO # ph
        
        match self.type:
            case 1: # heal
                self.color = PRASINO
            case 2: # point
                self.color = KITRINO
            case _: # python???? .. 0 + def AKA damage
                self.color = KOKKINO
                
    def move(self):
        self.y += 3 
    
    def draw(self):
        self.obj = pygame.draw.circle(self.root.screen, self.color, (self.x, self.y), self.rad)
    
class Player():
    def __init__(self, root: Game, name: str, keyc, color, x = None, y = None):
        self.root = root
        self.name = name
        self.color = color
        self.points = 0
        self.lives = 3
        self.remaning = self.lives
        self.fwa = 0 # frames without our friend
        self.uuid = uuid.uuid4().hex
        self.x = self.root.win_x / 2 if x is None else x # ti apesios & yuck tropos na kanei h python enan triadiko telesti
        self.y = self.root.win_y - 15 if y is None else y # x2
        self.patomay = self.root.win_y - 15
        self.vely = 0 # velocity
        self.gravity = 0.6
        self.drawPlayer = True

        self.flicker_start = 0
        
        if keyc is not None:
            self.bUp = keyc["up"] 
            self.bLeft = keyc["left"] 
            self.bRight = keyc["right"]
            self.keyc = True
        else:
            self.keyc = False

    def isPAlive(self):
         return self.remaning > 0
     
    def lives_remstr(self):
        str = ""
        for _ in range(self.remaning):
            str += "♥"
        if self.lives > self.remaning:
            for _ in range(self.lives-self.remaning):
                str += "×"
        return str
    
    def hurt(self):
        self.remaning -= 1
        self.drawPlayer = False
        self.fwa = 5
    
    def heal(self):
        if self.remaning + 1 > self.lives:
            self.padd(20)
        else:
            self.remaning += 1
    
    def padd(self, a = 10):
        self.points += a
    
    def draw(self, s = 1):
        if not self.drawPlayer:
            return
        self.hpos = 16 if self.y < self.patomay else 0
        pygame.draw.line(self.root.screen, self.color, (self.x + 5*s, self.y), (self.x, self.y + 10*s), 4*s)  # left leg
        pygame.draw.line(self.root.screen, self.color, (self.x + 5*s, self.y), (self.x + 10*s, self.y + 10*s), 4*s)  # right leg
        pygame.draw.line(self.root.screen, self.color, (self.x + 5*s, self.y - 10*s), (self.x + 5*s, self.y), 4*s)  # body
        pygame.draw.line(self.root.screen, self.color, (self.x + 5*s, self.y - 11*s), (self.x + 15*s, self.y - self.hpos*s), 4*s)  # left hand
        pygame.draw.line(self.root.screen, self.color, (self.x - 5*s, self.y - self.hpos*s), (self.x + 5*s, self.y - 11*s), 4*s)  # right hand
        pygame.draw.circle(self.root.screen, self.color, (self.x + 6*s, self.y - 15*s), 5*s)  # head
        
        
    def move(self):
        if not self.keyc:
            return
        
        if patimeno(self.bRight):
            if not self.x + 10 > self.root.win_x - 15:
                self.x += 10

        if patimeno(self.bLeft):
            if self.x - 10 > 0:
                self.x -= 10

        if molis_patithike(self.bUp) and self.y == self.patomay:
            self.vely = -12

        self.vely += self.gravity
        self.y += self.vely

        if self.y >= self.patomay:
            self.y = self.patomay
            self.vely = 0


game = Game("Python brrr")
game.launch()
game.runtime()