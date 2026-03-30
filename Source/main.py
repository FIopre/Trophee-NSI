import pyxel
import random
import math
from Secret_part import Secret


# besoin de rajouter plus d'ennemis


LOBBY = 0
GAME = 1
GAMEOVER = 2

ROOM_SIZE = 128
SPACE_BETWEEN_ROOM = ROOM_SIZE//4
CORRIDOR_SIZE = ROOM_SIZE//2
NUMBER_OF_ROOM = 20

PLAYER_WITHE = 16
PLAYER_HEIGHT = 16
PLAYER_VELOCITY = 0.3 # Si la velocite est au dessus de 1 le joueur peut finir bloquer dans les murs

BULLET_SIZE = 16
BULLET_LIFE = 40

MONSTRE_SIZE = 16

monstres = []
pick_ups = []
bullets = []

def isRoom(entitie,dungeon,direction):
    libre = False
    for i in range(len(dungeon.dungeonRoomPos)):
        if(dungeon.dungeonRoomPos[i][0] < entitie.x and dungeon.dungeonRoomPos[i][2]+dungeon.dungeonRoomPos[i][0] > entitie.x+PLAYER_WITHE and dungeon.dungeonRoomPos[i][1] < entitie.y and dungeon.dungeonRoomPos[i][3]+dungeon.dungeonRoomPos[i][1] > entitie.y+PLAYER_HEIGHT):
            if direction == 1 and dungeon.dungeonRoomPos[i][1] < entitie.y-1 and dungeon.dungeonRoomPos[i][3]+dungeon.dungeonRoomPos[i][1] > entitie.y+PLAYER_HEIGHT:
                libre = True
            if direction == 2 and dungeon.dungeonRoomPos[i][0] < entitie.x and dungeon.dungeonRoomPos[i][2]+dungeon.dungeonRoomPos[i][0] > entitie.x+PLAYER_WITHE+1:
                libre = True
            if direction == 3 and dungeon.dungeonRoomPos[i][1] < entitie.y and dungeon.dungeonRoomPos[i][3]+dungeon.dungeonRoomPos[i][1] > entitie.y+PLAYER_HEIGHT+1:
                libre = True
            if direction == 4 and dungeon.dungeonRoomPos[i][0] < entitie.x-1 and dungeon.dungeonRoomPos[i][2]+dungeon.dungeonRoomPos[i][0] > entitie.x+PLAYER_WITHE:
                libre = True
    return libre


class Dungeon:
    def __init__(self):
        self.iteration = NUMBER_OF_ROOM
        self.x = 0
        self.y = 0
        self.dungeonRoomPos = [] #x,y,w,h
        
        self.dungeonPath()
    
    def dungeonPath(self):
        for i in range(self.iteration):
            # Direction 1 = haut
            # Direction 2 = droite
            # Direction 3 = bas
            # Direction 4 = gauche
            direction = random.randint(1,4)
            self.dungeonRoomPos.append(self.corridor(direction))
            self.dungeonRoomPos.append(self.room(direction))
        #Piece final
        self.dungeonRoomPos.append(self.room(0))
    
    def draw(self,player):
        for i in range(len(self.dungeonRoomPos)):
            if i%2 == 0:
                pyxel.rect(self.dungeonRoomPos[i][0],self.dungeonRoomPos[i][1],self.dungeonRoomPos[i][2],self.dungeonRoomPos[i][3],7)
            else:
                pyxel.rect(self.dungeonRoomPos[i][0],self.dungeonRoomPos[i][1],self.dungeonRoomPos[i][2],self.dungeonRoomPos[i][3],6)
                
        pyxel.rect(self.dungeonRoomPos[len(self.dungeonRoomPos)-1][0],self.dungeonRoomPos[len(self.dungeonRoomPos)-1][1],self.dungeonRoomPos[len(self.dungeonRoomPos)-1][2],self.dungeonRoomPos[len(self.dungeonRoomPos)-1][3],9)
        
        pyxel.blt(self.dungeonRoomPos[len(self.dungeonRoomPos)-1][0]+self.dungeonRoomPos[i][2]//2-16,self.dungeonRoomPos[len(self.dungeonRoomPos)-1][1]+self.dungeonRoomPos[i][3]//2-32,0,0,128,32,32,9)
        pyxel.blt(self.dungeonRoomPos[len(self.dungeonRoomPos)-1][0]+self.dungeonRoomPos[i][2]//2-34,self.dungeonRoomPos[len(self.dungeonRoomPos)-1][1]+self.dungeonRoomPos[i][3]//2-16,0,0,160,16,16,9)
       
                
                
    def corridor(self, direction):
        xCorridor = self.x
        yCorridor = self.y
        if direction == 1:
            xCorridor += ROOM_SIZE//2 - CORRIDOR_SIZE//2
            yCorridor -= CORRIDOR_SIZE*2
            corridor = [xCorridor, yCorridor, CORRIDOR_SIZE, CORRIDOR_SIZE*3]
        elif direction == 2:
            xCorridor += ROOM_SIZE - CORRIDOR_SIZE
            yCorridor += ROOM_SIZE//2 - CORRIDOR_SIZE//2
            corridor = [xCorridor, yCorridor, CORRIDOR_SIZE*3, CORRIDOR_SIZE]
        elif direction == 3:
            xCorridor += ROOM_SIZE//2 - CORRIDOR_SIZE//2
            yCorridor += ROOM_SIZE - CORRIDOR_SIZE
            corridor = [xCorridor, yCorridor, CORRIDOR_SIZE, CORRIDOR_SIZE*3]
        else:
            xCorridor -= CORRIDOR_SIZE*2
            yCorridor += ROOM_SIZE//2 - CORRIDOR_SIZE//2
            corridor = [xCorridor, yCorridor, CORRIDOR_SIZE*3, CORRIDOR_SIZE]
        return corridor
            
    def room(self, direction):
        room = [self.x,self.y,ROOM_SIZE,ROOM_SIZE]
        self.generateZombie()
        if direction == 1:
            self.y -= ROOM_SIZE + SPACE_BETWEEN_ROOM
        elif direction == 2:
            self.x += ROOM_SIZE + SPACE_BETWEEN_ROOM
        elif direction == 3:
            self.y += ROOM_SIZE + SPACE_BETWEEN_ROOM
        elif direction == 4:
            self.x -= ROOM_SIZE + SPACE_BETWEEN_ROOM
        return room
    
    def generateZombie(self):
        nb_ennemie = random.randint(1,4)
        for i in range(nb_ennemie):
            #On genere pas de zombie dans la premiere salle
            if (self.x != 0 or self.y != 0):
                monstres.append(Zombie(self.x+random.randint(20,100),self.y+random.randint(20,100)))


class Bullet:
    def __init__(self, x,y,direction, bullet_range , bullet_size):
        self.x = x
        self.y = y
        self.direction = direction
        self.life_duration = pyxel.frame_count 
        self.is_alive = True
        self.bullet_size = bullet_size
        self.bullet_range = bullet_range
    
    def update(self):
        if self.direction == 1:
            self.y -= 2
        elif self.direction == 2:
            self.x += 2
        elif self.direction == 3:
            self.y += 2
        else:
            self.x -= 2
        
        if pyxel.frame_count - self.life_duration > BULLET_LIFE + self.bullet_range:
            
            frame = pyxel.frame_count % 11
            if frame == 10:
                self.is_alive = False
    
    def draw(self):
        if self.direction == 1:
            pyxel.blt(self.x,self.y,0,16,32,16,16,0,270, 1 + self.bullet_size/10)
        elif self.direction == 2:
            pyxel.blt(self.x,self.y,0,16,32,16,16,0,0, 1 + self.bullet_size/10)
        elif self.direction == 3:
            pyxel.blt(self.x,self.y,0,16,32,16,16,0,90, 1 + self.bullet_size/10)
        else:
            pyxel.blt(self.x,self.y,0,16,32,16,16,0,180, 1 + self.bullet_size/10)
        
        if pyxel.frame_count - self.life_duration > BULLET_LIFE + self.bullet_range:
            frame = pyxel.frame_count % 11
            if frame == 0 or frame == 1 :
                pyxel.blt(self.x,self.y,0,0,48,16,16,0,0, 1 + self.bullet_size/10)
            elif frame == 2 or frame == 3 : 
                pyxel.blt(self.x,self.y,0,16,48,16,16,0,0, 1 + self.bullet_size/10)
            elif frame == 4 or frame == 5: 
                pyxel.blt(self.x,self.y,0,32,48,16,16,0,0, 1 + self.bullet_size/10)
            elif frame == 6 or frame == 7 :
                pyxel.blt(self.x,self.y,0,48,48,16,16,0,0, 1 + self.bullet_size/10)
            elif frame == 8 or frame == 9 :
                pyxel.blt(self.x,self.y,0,64,48,16,16,0,0, 1 + self.bullet_size/10)
        
class Player:
    def __init__(self):
        self.PlayerVie = {
            "Coeur": 3,
            "Vie":3,
            "CoeurBleu": 0
        }
        
        self.x = 56
        self.y = 56
        # Direction 1 = haut
        # Direction 2 = droite
        # Direction 3 = bas
        # Direction 4 = gauche
        self.flip = 1
        self.direction = 2
        self.isAttacking = False
        self.attackDuration = 0
        self.attack_direction = 2
        self.noClip = False
        self.hitable = True
        self.hitCd = 0
        self.minimap_open = False
        
        self.AttackAnimationFrame=0
        
        
        self.isWalking = False
        
        
        self.range = 1
        self.attack_size = 1
        
    def deplacement(self,dungeon):
        if pyxel.btn(pyxel.KEY_D):
            self.direction = 2
            if isRoom(self,dungeon,self.direction) or self.noClip == True:
                self.x = self.x + PLAYER_VELOCITY
                self.isWalking = True
                self.flip = 1
        if pyxel.btn(pyxel.KEY_Q):
            self.direction = 4
            if isRoom(self,dungeon,self.direction) or self.noClip == True:
                self.x = self.x - PLAYER_VELOCITY
                self.isWalking = True
                self.flip = -1
        if pyxel.btn(pyxel.KEY_S):
            self.direction = 3
            if isRoom(self,dungeon,self.direction) or self.noClip == True:
                self.y = self.y + PLAYER_VELOCITY
                self.isWalking = True
        if pyxel.btn(pyxel.KEY_Z):
            self.direction = 1
            if isRoom(self,dungeon,self.direction) or self.noClip == True:
                self.y = self.y - PLAYER_VELOCITY
                self.isWalking = True
                
        if pyxel.btnr(pyxel.KEY_D) or pyxel.btnr(pyxel.KEY_Q) or pyxel.btnr(pyxel.KEY_S) or pyxel.btnr(pyxel.KEY_Z):
            self.isWalking = False
            
        if self.x > dungeon.dungeonRoomPos[len(dungeon.dungeonRoomPos)-1][0]+dungeon.dungeonRoomPos[len(dungeon.dungeonRoomPos)-1][2]//2-18 and dungeon.dungeonRoomPos[len(dungeon.dungeonRoomPos)-1][0]+dungeon.dungeonRoomPos[len(dungeon.dungeonRoomPos)-1][2]//2+6 > self.x and self.y > dungeon.dungeonRoomPos[len(dungeon.dungeonRoomPos)-1][1]+dungeon.dungeonRoomPos[len(dungeon.dungeonRoomPos)-1][3]//2-42 and dungeon.dungeonRoomPos[len(dungeon.dungeonRoomPos)-1][1]+dungeon.dungeonRoomPos[len(dungeon.dungeonRoomPos)-1][3]//2 > self.y:
            #self.PlayerVie = {"Coeur": 0,"Vie":0,"CoeurBleu": 0} donc renvoit a la mort du player
            return "FIN"
            
    
    def attack(self):
        if self.isAttacking == False:
            if pyxel.btn(pyxel.KEY_RIGHT):
                self.attack_direction = 2
                self.isAttacking = True
                self.attackDuration = pyxel.frame_count
                #bullets.append(Bullet(self.x,self.y,self.attack_direction,self.range,self.attack_size))
            elif pyxel.btn(pyxel.KEY_LEFT):
                self.attack_direction = 4
                self.isAttacking = True
                self.attackDuration = pyxel.frame_count
                #bullets.append(Bullet(self.x,self.y,self.attack_direction,self.range,self.attack_size))
            elif pyxel.btn(pyxel.KEY_UP):
                self.attack_direction = 1
                self.isAttacking = True
                self.attackDuration = pyxel.frame_count
                #bullets.append(Bullet(self.x,self.y,self.attack_direction,self.range,self.attack_size))
            elif pyxel.btn(pyxel.KEY_DOWN):
                self.attack_direction = 3
                self.isAttacking = True
                self.attackDuration = pyxel.frame_count
                #bullets.append(Bullet(self.x,self.y,self.attack_direction,self.range,self.attack_size))
    
    def update(self, dungeon):
        if pyxel.btnp(pyxel.KEY_P):
            self.noClip = True
        self.deplacement(dungeon)
        if self.deplacement(dungeon) == "FIN":
            return "FIN"

        pyxel.camera(self.x-56, self.y-56)
        self.attack()
        
        if pyxel.btnp(pyxel.KEY_TAB):
            self.minimap_open = not self.minimap_open
            
        if self.attackDuration+15 < pyxel.frame_count:
            self.isAttacking = False
        if self.hitable == False and pyxel.frame_count - self.hitCd > 15:
            self.hitable = True
    
    def draw(self):
        vie = self.PlayerVie["Vie"]
        for i in range(self.PlayerVie["Coeur"]) : 
            if vie > 0:
                vie=vie-1
                pyxel.blt(self.x-57+16*i,self.y-57,0,0,96,16,16,5)
            else:
                pyxel.blt(self.x-57+16*i,self.y-57,0,16,96,16,16,5)
        for i in range(self.PlayerVie["CoeurBleu"]) :
            pyxel.blt(self.x-57+18*i,self.y-41,0,32,96,16,16,0)

        if self.minimap_open:
            pyxel.rectb(self.x-56,self.y-56,128,128,9)
            pyxel.rect(self.x-56,self.y-56,128,128,10)
        
        #AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
        frame = pyxel.frame_count % 16
        
        if self.isAttacking == False or self.AttackAnimationFrame > 13:
            self.AttackAnimationFrame = 0
        else:
            self.AttackAnimationFrame = self.AttackAnimationFrame + 1
                
        if self.isWalking==True:
            if frame == 0 or frame == 1 or frame == 2 or frame == 3:
                pyxel.blt(self.x,self.y+10,0,0,74,16*self.flip,6,0)
            elif frame == 4 or frame == 5 or frame == 6 or frame == 7: 
                pyxel.blt(self.x,self.y+10,0,16,74,16*self.flip,6,0)
            elif frame == 8 or frame == 9 or frame == 10 or frame == 11: 
                pyxel.blt(self.x,self.y+10,0,32,74,16*self.flip,6,0)
            elif frame == 12 or frame == 13 or frame == 14 or frame == 15:
                pyxel.blt(self.x,self.y+10,0,48,74,16*self.flip,6,0)
        else:
            pyxel.blt(self.x,self.y+10,0,0,74,16*self.flip,6,0)
            
        if self.isAttacking==False : 
            if self.isWalking==True:
                if frame == 0 or frame == 1 or frame == 2 or frame == 3:
                    pyxel.blt(self.x,self.y,0,0,64,16*self.flip,10,0)
                elif frame == 4 or frame == 5 or frame == 6 or frame == 7:  
                    pyxel.blt(self.x,self.y,0,16,64,16*self.flip,10,0)
                elif frame == 8 or frame == 9 or frame == 10 or frame == 11: 
                    pyxel.blt(self.x,self.y,0,32,64,16*self.flip,10,0)
                elif frame == 12 or frame == 13 or frame == 14 or frame == 15:
                    pyxel.blt(self.x,self.y,0,48,64,16*self.flip,10,0)
            else:
                pyxel.blt(self.x,self.y,0,0,64,16*self.flip,10,0)
        else :
            
                
                
            if self.AttackAnimationFrame >= 0 and self.AttackAnimationFrame < 4 :
                pyxel.blt(self.x,self.y,0,64,64,16*self.flip,10,0)
            elif self.AttackAnimationFrame >= 4 and self.AttackAnimationFrame < 8:  
                pyxel.blt(self.x,self.y,0,80,64,16*self.flip,10,0)
            elif self.AttackAnimationFrame >= 8 and self.AttackAnimationFrame < 12 : 
                pyxel.blt(self.x,self.y,0,96,64,16*self.flip,10,0)
            elif self.AttackAnimationFrame  >= 12 and self.AttackAnimationFrame <17:
                pyxel.blt(self.x,self.y,0,112,64,16*self.flip,10,0)
                if self.AttackAnimationFrame  == 13:
                    bullets.append(Bullet(self.x,self.y,self.attack_direction,self.range,self.attack_size))
        
            
            
            
    
    def reset(self):
        self.x = 60
        self.y = 60
        self.direction = 2
        self.PlayerVie["Vie"] = 3

class Objet:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.is_alive = True
        
    def update(self, player):
        if player.x < self.x+8 and player.x > self.x-8 and player.y < self.y+8 and player.y > self.y-8:
            self.utility(player)
    def utility(self):
        pass

class Coeur(Objet):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.is_alive = True
    def utility(self, player):
        if player.PlayerVie["Coeur"] > player.PlayerVie["Vie"]:
            player.PlayerVie["Vie"] = player.PlayerVie["Vie"] + 1
            self.is_alive = False
    def draw(self):
        pyxel.blt(self.x,self.y,0,0,112,16,16,0)
        
class CoeurBleu(Objet):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.is_alive = True
    def utility(self, player):
        player.PlayerVie["CoeurBleu"] = player.PlayerVie["CoeurBleu"] + 1
        self.is_alive = False
    def draw(self):
        pyxel.blt(self.x,self.y,0,16,112,16,16,0)



class Chest(Objet):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.is_alive = True
    def utility(self, player):
        self.is_alive = False
    def draw(self):
        pyxel.blt(self.x,self.y,0,0,80,16,16,0)
        
class AmeSize(Objet):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.is_alive = True
    def utility(self, player):
        player.attack_size = player.attack_size + 1
        self.is_alive = False
    def draw(self):
        pyxel.blt(self.x,self.y,0,16,80,16,16,0)
        
class AmeRange(Objet):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.is_alive = True
    def utility(self, player):
        player.range = player.range + 1
        self.is_alive = False
    def draw(self):
        pyxel.blt(self.x,self.y,0,32,80,16,16,0)

class AmeVie(Objet):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.is_alive = True
    def utility(self, player):
        if player.PlayerVie["Coeur"] < 8:
            player.PlayerVie["Coeur"] = player.PlayerVie["Coeur"] + 1
            self.is_alive = False
    def draw(self):
        pyxel.blt(self.x,self.y,0,48,80,16,16,0)

            
#Ne pas utiliser la class monstre directement
class Monstre:
    #Parametre par default (ceux du zombie), ces parametre sont la a but informatif
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.status = "Walking"
        self.velocity = random.uniform(0.1,0.9)
        self.attacking = 0
        self.is_attacking = False
        self.flip = 1
        self.dealDmg = False
        self.is_alive = True
        self.direction = 2
        self.range_detection = 60
        self.attack_range = 8
        self.hp = 3
        self.hit_cd = 0
        self.hitable = True

    def deplacement(self,player,dungeon):
        #Deplacement tout droit vers le joueur
        if(self.detected(player)):
            if player.x > self.x:
                self.direction = 2
                if isRoom(self,dungeon,self.direction):
                    self.flip = 1 
                    self.x = self.x + self.velocity
            if player.x < self.x:
                self.direction = 4
                if isRoom(self,dungeon,self.direction):
                    self.flip = -1 
                    self.x = self.x - self.velocity
            if player.y > self.y:
                self.direction = 3
                if isRoom(self,dungeon,self.direction):
                    self.y = self.y + self.velocity
            if player.y < self.y:
                self.direction = 1
                if isRoom(self,dungeon,self.direction):
                    self.y = self.y - self.velocity
                    
    def drop(self):
        chanceDeDrop = random.randint(1,10)
        objetDropped = random.randint(1,4)
        chanceDeDropAmelioration = random.randint(1,50)
        
        if chanceDeDrop==10:
            if objetDropped == 4:
                pick_ups.append(CoeurBleu(self.x,self.y))
            else:
                pick_ups.append(Coeur(self.x,self.y))
            
            
        if chanceDeDropAmelioration == 50:
            if objetDropped == 4 :
                pick_ups.append(Chest(self.x,self.y))
            elif objetDropped == 3 :
                pick_ups.append(AmeSize(self.x,self.y))
            elif objetDropped == 2 :
                pick_ups.append(AmeRange(self.x,self.y))
            elif objetDropped == 1 :
                pick_ups.append(AmeVie(self.x,self.y))
            
        return
 
    
    def detected(self,player):
        return self.x - self.range_detection < player.x < self.x + self.range_detection and self.y - self.range_detection < player.y < self.y + self.range_detection
    
    def update(self,player,dungeon):

        if self.hp <= 0:
            self.is_alive = False
        if pyxel.frame_count-self.hit_cd>10:
            self.hitable = True
        if math.sqrt((player.x-self.x)**2+(player.y-self.y)**2) <= self.attack_range and self.isAttacking == False:
            self.attacking = pyxel.frame_count
            self.isAttacking = True
            
        if pyxel.frame_count-24 < self.attacking:
            self.status = "Attacking"
            if pyxel.frame_count-18 > self.attacking:
                self.dealDmg = True
        else:
            self.isAttacking = False
            self.dealDmg = False
            self.status = "Walking"
        
        if self.status == "Walking":
            self.deplacement(player,dungeon)
        
        if self.dealDmg == True:
            if player.x < self.x+8 and player.x > self.x-8 and player.y < self.y+8 and player.y > self.y-8 and player.hitable:
                if player.PlayerVie["CoeurBleu"] >= 1 :
                    player.PlayerVie["CoeurBleu"] -= 1
                else:
                    player.PlayerVie["Vie"] -= 1
                player.hitCd = pyxel.frame_count
                player.hitable = False
    
    
     
                
class Zombie(Monstre):
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.status = "Walking"
        self.velocity = random.uniform(0.1,0.9)
        self.attacking = 0
        self.is_attacking = False
        self.flip = 1
        self.dealDmg = False
        self.is_alive = True
        self.direction = 2
        self.range_detection = 60
        self.attack_range = 8
        self.hp = 3
        self.hit_cd = 0
        self.hitable = True
    
    def draw(self):
        if pyxel.frame_count-24 < self.attacking:
            # Animation d'attaque
            if pyxel.frame_count-6 < self.attacking:
                pyxel.blt(self.x,self.y,0,0,16,16*self.flip,16,0)
            elif pyxel.frame_count-12 < self.attacking:
                pyxel.blt(self.x,self.y,0,16,16,16*self.flip,16,0)
            elif pyxel.frame_count-18 < self.attacking:
                pyxel.blt(self.x,self.y,0,32,16,16*self.flip,16,0)
            else:
                pyxel.blt(self.x,self.y,0,48,16,16*self.flip,16,0)
        else:
            # Animation de marche*
            if self.velocity > 0.3 and self.velocity < 0.7:
                frame = pyxel.frame_count % 8
                if frame == 0 or frame == 1 :
                    pyxel.blt(self.x,self.y,0,0,0,16*self.flip,16,0)
                elif frame == 2 or frame == 3 : 
                    pyxel.blt(self.x,self.y,0,16,0,16*self.flip,16,0)
                elif frame == 4 or frame == 5: 
                    pyxel.blt(self.x,self.y,0,32,0,16*self.flip,16,0)
                elif frame == 6 or frame == 7 :
                    pyxel.blt(self.x,self.y,0,48,0,16*self.flip,16,0)
            elif self.velocity > 0.6:
                frame = pyxel.frame_count % 4
                if frame == 0:
                    pyxel.blt(self.x,self.y,0,0,0,16*self.flip,16,0)
                elif frame == 1 : 
                    pyxel.blt(self.x,self.y,0,16,0,16*self.flip,16,0)
                elif frame == 2: 
                    pyxel.blt(self.x,self.y,0,32,0,16*self.flip,16,0)
                elif frame == 3:
                    pyxel.blt(self.x,self.y,0,48,0,16*self.flip,16,0)
            elif self.velocity < 0.4 :
                frame = pyxel.frame_count % 16
                if frame == 0 or frame == 1 or frame == 2 or frame == 3:
                    pyxel.blt(self.x,self.y,0,0,0,16*self.flip,16,0)
                elif frame == 4 or frame == 5 or frame == 6 or frame == 7: 
                    pyxel.blt(self.x,self.y,0,16,0,16*self.flip,16,0)
                elif frame == 8 or frame == 9 or frame == 10 or frame == 11: 
                    pyxel.blt(self.x,self.y,0,32,0,16*self.flip,16,0)
                elif frame == 12 or frame == 13 or frame == 14 or frame == 15:
                    pyxel.blt(self.x,self.y,0,48,0,16*self.flip,16,0)
        self.isTakingDamage()
    
    def isTakingDamage(self):
        if not self.hitable:
            frame = pyxel.frame_count % 11
            if frame == 0 or frame == 1 :
                pyxel.blt(self.x,self.y,0,0,48,16,16,0)
            elif frame == 2 or frame == 3 : 
                pyxel.blt(self.x,self.y,0,16,48,16,16,0)
            elif frame == 4 or frame == 5: 
                pyxel.blt(self.x,self.y,0,32,48,16,16,0)
            elif frame == 6 or frame == 7 :
                pyxel.blt(self.x,self.y,0,48,48,16,16,0)
            elif frame == 8 or frame == 9 :
                pyxel.blt(self.x,self.y,0,64,48,16,16,0)
    '''def vecteur(self, player):
        vecx=self.x-player.x
        vecy=self.y-player.y
        vecxy=[vecx, vecy]
        pyxel.rect(vecxy[0], vecxy[1], 2,2,8)
        
        return vecxy'''


class App: 
    def __init__(self):
        pyxel.init(128, 128, title="Slayer")

        pyxel.load("musique.pyxres")
        
        pyxel.playm(0,0,True)
        
        pyxel.load("res.pyxres")
        
        self.scene = LOBBY
        
        self.player = Player()
        self.dungeon = Dungeon()
        self.secret = Secret()
        
        pyxel.run(self.update, self.draw)
        
    def update(self):
        if self.scene == LOBBY:
            self.update_lobby()
        elif self.scene == GAME:
            self.update_game()
        elif self.scene == GAMEOVER:
            self.update_gameover()
        elif self.scene == 666:
            self.secret.update()

    
    def update_lobby(self):
        pyxel.mouse(True)
        if 48 <= pyxel.mouse_x <= 80 and 60 <= pyxel.mouse_y <= 70:
            if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                self.scene = GAME
    
    def update_game(self):
        pyxel.mouse(False)
        self.player.update(self.dungeon)
        if self.player.update(self.dungeon) == "FIN":
            pyxel.camera(0,0)
            self.scene = 666
        for bullet in bullets:
            bullet.update()
        for objet in pick_ups:
            objet.update(self.player)
        for monstre in monstres:
            monstre.update(self.player,self.dungeon)
            
            # Si la balle touche un ennemie elle ce detruit et le monstre perd 1 hp
            for bullet in bullets:
                if monstre.x < bullet.x + BULLET_SIZE and monstre.x + MONSTRE_SIZE > bullet.x and monstre.y < bullet.y + BULLET_SIZE and monstre.y + MONSTRE_SIZE > bullet.y and monstre.hitable:
                    monstre.hp -= 1
                    monstre.hit_cd = pyxel.frame_count
                    monstre.hitable = False
                    bullet.is_alive = False
        for objet in pick_ups:
            if objet.is_alive == False:
                pick_ups.remove(objet)
        
        if self.player.PlayerVie["Vie"] <= 0:
            self.scene = GAMEOVER
        
        # Clear les mobs mort
        for monstre in monstres:
            if monstre.is_alive == False:
                monstre.drop()
                monstres.remove(monstre)
        # Clear les balles "morte"
        for bullet in bullets:
            if bullet.is_alive == False:
                bullets.remove(bullet)
    
    def update_gameover(self):
        pyxel.camera(0,0)
        pyxel.mouse(True)
        monstres.clear()
        self.player.reset()
        if 48 <= pyxel.mouse_x <= 80 and 60 <= pyxel.mouse_y <= 70:
            if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                self.dungeon = Dungeon()
                self.scene = GAME
    
    def draw(self):
        if self.scene == LOBBY:
            self.draw_lobby()
        elif self.scene == GAME:
            self.draw_game()
        elif self.scene == GAMEOVER:
            self.draw_gameover()
        elif self.scene == 666:
            self.secret.draw()
        
    def draw_lobby(self):
        pyxel.cls(3)
        #lore
        pyxel.text(5,22,"Tu ne te rapelles plus comment",7)
        pyxel.text(5,28,"tu es arrive ici, mais tu sais",7)
        pyxel.text(5,34,"que ton chien c'est perdu dans",7)
        pyxel.text(5,40,"cette cave, trouve ton chien ", 7)
        pyxel.text(5,46,"Doug et enfuit toi", 7)
        if 48 <= pyxel.mouse_x <= 80 and 60 <= pyxel.mouse_y <= 70:
            pyxel.rectb(48,60,32,10,1)
            pyxel.rect(49,61,30,8,5)
            pyxel.text(56,62,"Play",7)
        else:
            pyxel.rectb(48,60,32,10,1)
            pyxel.rect(49,61,30,8,6)
            pyxel.text(56,62,"Play",0)
    
    def draw_game(self):
        pyxel.cls(0)
        self.dungeon.draw(self.player)
        for bullet in bullets:
            bullet.draw()
        for objet in pick_ups:
            objet.draw()
        for monstre in monstres:
            monstre.draw()
        self.player.draw()
        

    def draw_gameover(self):
        pyxel.cls(8)
        if 48 <= pyxel.mouse_x <= 80 and 60 <= pyxel.mouse_y <= 70:
            pyxel.rectb(48,60,32,10,1)
            pyxel.rect(49,61,30,8,5)
            pyxel.text(51,62,"Respawn",7)
        else:
            pyxel.rectb(48,60,32,10,1)
            pyxel.rect(49,61,30,8,6)
            pyxel.text(51,62,"Respawn",0)


App()