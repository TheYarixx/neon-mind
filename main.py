import pygame
import random
import math

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Neon Mind")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
NEON_BLUE = (0, 240, 255)
NEON_VIOLET = (184, 41, 255)
DARK_BLUE = (0, 100, 120)

clock = pygame.time.Clock()
FPS = 60

font_large = pygame.font.Font(None, 72)
font_medium = pygame.font.Font(None, 48)
font_small = pygame.font.Font(None, 32)

def draw_text(text, font, color, x, y, center=True):
    rendered = font.render(str(text), True, color)
    rect = rendered.get_rect()
    if center:
        final_x = int(x - rect.width / 2)
        final_y = int(y - rect.height / 2)
    else:
        final_x = int(x)
        final_y = int(y)
    screen.blit(rendered, (final_x, final_y))

def draw_glowing_rect(x, y, width, height, color, glow_intensity=3):
    x_int = int(x)
    y_int = int(y)
    w_int = int(width)
    h_int = int(height)
    
    count = glow_intensity
    while count > 0:
        offset = count * 2
        gx = x_int - offset
        gy = y_int - offset
        gw = w_int + offset * 2
        gh = h_int + offset * 2
        rect_tuple = (gx, gy, gw, gh)
        pygame.draw.rect(screen, color, rect_tuple, 1)
        count = count - 1
    
    main_rect = (x_int, y_int, w_int, h_int)
    pygame.draw.rect(screen, color, main_rect, 2)

def draw_glowing_circle(x, y, radius, glow_color, glow_intensity=3):
    x_int = int(x)
    y_int = int(y)
    r_int = int(radius)
    
    count = glow_intensity
    while count > 0:
        r_glow = r_int + count * 2
        center_pos = (x_int, y_int)
        pygame.draw.circle(screen, glow_color, center_pos, r_glow, 1)
        count = count - 1
    
    center_pos = (x_int, y_int)
    pygame.draw.circle(screen, glow_color, center_pos, r_int, 2)

def fade_transition():
    alpha = 0
    while alpha < 50:
        screen.fill(BLACK)
        pygame.display.flip()
        clock.tick(FPS)
        alpha = alpha + 1

def intro_screen():
    alpha = 0
    increasing = True
    timer = 0
    stage = 0
    
    running = True
    while running and timer < 20000:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if stage < 3:
                    stage = stage + 1
                    timer = 0
                else:
                    return True
        
        screen.fill(BLACK)
        
        if increasing:
            alpha = alpha + 3
            if alpha >= 255:
                alpha = 255
                increasing = False
        else:
            alpha = alpha - 3
            if alpha <= 100:
                alpha = 100
                increasing = True
        
        if stage == 0:
            draw_text("NEON MIND", font_large, NEON_BLUE, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50)
            if timer > 2000:
                draw_text("Recupera tu mente...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 50)
            if timer > 3500:
                draw_text("Presiona cualquier tecla", font_small, WHITE, SCREEN_WIDTH//2, SCREEN_HEIGHT - 100)
        
        elif stage == 1:
            draw_text("Hace tres meses...", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 150)
            draw_text("Un accidente cambio todo", font_small, WHITE, SCREEN_WIDTH//2, 250)
            draw_text("El impacto fue brutal", font_small, WHITE, SCREEN_WIDTH//2, 300)
            draw_text("Y cuando desperte...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 350)
            draw_text("Ya no recordaba quien era", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 400)
            if timer > 1000:
                draw_text("Presiona cualquier tecla", font_small, WHITE, SCREEN_WIDTH//2, SCREEN_HEIGHT - 100)
        
        elif stage == 2:
            draw_text("Los doctores dijeron que era temporal", font_small, WHITE, SCREEN_WIDTH//2, 200)
            draw_text("Que los recuerdos volverian solos", font_small, WHITE, SCREEN_WIDTH//2, 250)
            draw_text("Pero pasaron los dias... las semanas...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 320)
            draw_text("Y mi mente seguia vacia", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 370)
            if timer > 1000:
                draw_text("Presiona cualquier tecla", font_small, WHITE, SCREEN_WIDTH//2, SCREEN_HEIGHT - 100)
        
        elif stage == 3:
            draw_text("Hoy es diferente", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 200)
            draw_text("Siento algo... una conexion", font_small, WHITE, SCREEN_WIDTH//2, 280)
            draw_text("Como si mi mente intentara despertar", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 330)
            draw_text("Es momento de recuperar lo que perdi", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 380)
            if timer > 1000:
                draw_text("Presiona cualquier tecla para comenzar", font_small, WHITE, SCREEN_WIDTH//2, SCREEN_HEIGHT - 100)
        
        pygame.display.flip()
        clock.tick(FPS)
        timer = timer + clock.get_time()
    
    return True

def show_narrative(text, duration=3000):
    timer = 0
    lines = text.split("|")
    
    running = True
    while running and timer < duration:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                return True
        
        screen.fill(BLACK)
        
        count = 0
        while count < 5:
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            size = random.randint(1, 3)
            pygame.draw.circle(screen, NEON_VIOLET, (x, y), size)
            count = count + 1
        
        y_offset = SCREEN_HEIGHT // 2 - (len(lines) * 25)
        for line in lines:
            draw_text(line, font_small, NEON_BLUE, SCREEN_WIDTH//2, y_offset)
            y_offset = y_offset + 50
        
        if timer > 1000:
            draw_text("Presiona cualquier tecla...", font_small, WHITE, SCREEN_WIDTH//2, SCREEN_HEIGHT - 50)
        
        pygame.display.flip()
        clock.tick(FPS)
        timer = timer + clock.get_time()
    
    return True

def level1_fragments():
    symbols = ['A', 'B', 'C', 'D', 'E', 'F']
    grid_symbols = symbols + symbols
    random.shuffle(grid_symbols)
    
    revealed = []
    matched = []
    i = 0
    while i < 12:
        revealed.append(False)
        matched.append(False)
        i = i + 1
    
    first_choice = None
    second_choice = None
    lock_time = 0
    attempts = 0
    
    grid_x = 200
    grid_y = 150
    cell_size = 80
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.MOUSEBUTTONDOWN and lock_time == 0:
                mouse_pos = pygame.mouse.get_pos()
                mx = mouse_pos[0]
                my = mouse_pos[1]
                
                i = 0
                while i < 12:
                    row = i // 4
                    col = i % 4
                    x = grid_x + col * (cell_size + 20)
                    y = grid_y + row * (cell_size + 20)
                    
                    if x < mx < x + cell_size and y < my < y + cell_size:
                        if not revealed[i] and not matched[i]:
                            revealed[i] = True
                            
                            if first_choice is None:
                                first_choice = i
                            elif second_choice is None:
                                second_choice = i
                                lock_time = pygame.time.get_ticks()
                                attempts = attempts + 1
                    i = i + 1
        
        screen.fill(BLACK)
        
        draw_text("FRAGMENTOS", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 50)
        draw_text("Intentos: " + str(attempts), font_small, WHITE, SCREEN_WIDTH//2, 100)
        
        i = 0
        while i < 12:
            row = i // 4
            col = i % 4
            x = grid_x + col * (cell_size + 20)
            y = grid_y + row * (cell_size + 20)
            
            if matched[i]:
                draw_glowing_rect(x, y, cell_size, cell_size, NEON_VIOLET, 2)
            elif revealed[i]:
                draw_glowing_rect(x, y, cell_size, cell_size, NEON_BLUE, 2)
                draw_text(grid_symbols[i], font_large, NEON_BLUE, x + cell_size//2, y + cell_size//2)
            else:
                draw_glowing_rect(x, y, cell_size, cell_size, DARK_BLUE, 1)
            i = i + 1
        
        if lock_time > 0 and pygame.time.get_ticks() - lock_time > 800:
            if grid_symbols[first_choice] == grid_symbols[second_choice]:
                matched[first_choice] = True
                matched[second_choice] = True
            else:
                revealed[first_choice] = False
                revealed[second_choice] = False
            
            first_choice = None
            second_choice = None
            lock_time = 0
        
        all_matched = True
        for m in matched:
            if not m:
                all_matched = False
                break
        
        if all_matched:
            draw_text("MEMORIA RESTAURADA!", font_medium, NEON_VIOLET, SCREEN_WIDTH//2, SCREEN_HEIGHT - 80)
            pygame.display.flip()
            pygame.time.wait(2000)
            return True
        
        pygame.display.flip()
        clock.tick(FPS)

def level2_connections():
    nodes = [(200, 300), (400, 200), (600, 300), (400, 400), (300, 500), (500, 500)]
    correct_order = [0, 1, 2, 3, 5, 4]
    player_order = []
    node_radius = 30
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                mx = mouse_pos[0]
                my = mouse_pos[1]
                
                i = 0
                while i < len(nodes):
                    nx = nodes[i][0]
                    ny = nodes[i][1]
                    dist = math.sqrt((mx - nx)**2 + (my - ny)**2)
                    if dist < node_radius and i not in player_order:
                        player_order.append(i)
                        
                        is_correct = True
                        j = 0
                        while j < len(player_order):
                            if player_order[j] != correct_order[j]:
                                is_correct = False
                                break
                            j = j + 1
                        
                        if not is_correct:
                            player_order = []
                        break
                    i = i + 1
        
        screen.fill(BLACK)
        
        draw_text("CONEXIONES", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 50)
        draw_text("Conecta los nodos en orden", font_small, WHITE, SCREEN_WIDTH//2, 100)
        
        i = 0
        while i < len(player_order) - 1:
            start = nodes[player_order[i]]
            end = nodes[player_order[i + 1]]
            pygame.draw.line(screen, NEON_VIOLET, start, end, 3)
            i = i + 1
        
        i = 0
        while i < len(nodes):
            x = nodes[i][0]
            y = nodes[i][1]
            if i in player_order:
                draw_glowing_circle(x, y, node_radius, NEON_VIOLET, 3)
                pos = player_order.index(i) + 1
                draw_text(str(pos), font_small, WHITE, x, y)
            else:
                draw_glowing_circle(x, y, node_radius, NEON_BLUE, 2)
            i = i + 1
        
        if player_order == correct_order:
            draw_text("CONEXIONES RESTAURADAS!", font_medium, NEON_VIOLET, SCREEN_WIDTH//2, SCREEN_HEIGHT - 80)
            pygame.display.flip()
            pygame.time.wait(2000)
            return True
        
        pygame.display.flip()
        clock.tick(FPS)

def level3_dark_maze():
    maze = [
        [1,1,1,1,1,1,1,1,1,1],
        [1,0,0,0,1,0,0,0,0,1],
        [1,0,1,0,1,0,1,1,0,1],
        [1,0,1,0,0,0,0,1,0,1],
        [1,0,1,1,1,1,0,1,0,1],
        [1,0,0,0,0,0,0,1,0,1],
        [1,1,1,1,1,1,0,0,0,1],
        [1,1,1,1,1,1,1,1,1,1]
    ]
    
    cell_size = 60
    player_x = 1
    player_y = 1
    goal_x = 8
    goal_y = 6
    vision_radius = 120
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                new_x = player_x
                new_y = player_y
                
                if event.key == pygame.K_LEFT:
                    new_x = new_x - 1
                elif event.key == pygame.K_RIGHT:
                    new_x = new_x + 1
                elif event.key == pygame.K_UP:
                    new_y = new_y - 1
                elif event.key == pygame.K_DOWN:
                    new_y = new_y + 1
                
                if 0 <= new_y < len(maze) and 0 <= new_x < len(maze[0]):
                    if maze[new_y][new_x] == 0:
                        player_x = new_x
                        player_y = new_y
        
        screen.fill(BLACK)
        
        draw_text("LABERINTO OSCURO", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 30)
        draw_text("Usa las flechas", font_small, WHITE, SCREEN_WIDTH//2, 70)
        
        offset_x = 100
        offset_y = 120
        
        row = 0
        while row < len(maze):
            col = 0
            while col < len(maze[0]):
                x = offset_x + col * cell_size
                y = offset_y + row * cell_size
                
                px = offset_x + player_x * cell_size + cell_size // 2
                py = offset_y + player_y * cell_size + cell_size // 2
                cx = x + cell_size // 2
                cy = y + cell_size // 2
                dist = math.sqrt((px - cx)**2 + (py - cy)**2)
                
                if dist < vision_radius and maze[row][col] == 1:
                    pygame.draw.rect(screen, DARK_BLUE, (x, y, cell_size, cell_size))
                
                col = col + 1
            row = row + 1
        
        gx = offset_x + goal_x * cell_size + cell_size // 2
        gy = offset_y + goal_y * cell_size + cell_size // 2
        px = offset_x + player_x * cell_size + cell_size // 2
        py = offset_y + player_y * cell_size + cell_size // 2
        dist_to_goal = math.sqrt((px - gx)**2 + (py - gy)**2)
        
        if dist_to_goal < vision_radius:
            draw_glowing_circle(gx, gy, 15, NEON_VIOLET, 3)
        
        draw_glowing_circle(px, py, 20, NEON_BLUE, 4)
        
        if player_x == goal_x and player_y == goal_y:
            draw_text("LUZ ENCONTRADA!", font_medium, NEON_VIOLET, SCREEN_WIDTH//2, SCREEN_HEIGHT - 50)
            pygame.display.flip()
            pygame.time.wait(2000)
            return True
        
        pygame.display.flip()
        clock.tick(FPS)

def level4_switches():
    switches = [
        {'pos': (200, 300), 'active': False, 'id': 1},
        {'pos': (400, 200), 'active': False, 'id': 2},
        {'pos': (600, 300), 'active': False, 'id': 3},
        {'pos': (400, 400), 'active': False, 'id': 4}
    ]
    correct_sequence = [1, 3, 2, 4]
    current_sequence = []
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                mx = mouse_pos[0]
                my = mouse_pos[1]
                
                for switch in switches:
                    sx = switch['pos'][0]
                    sy = switch['pos'][1]
                    if abs(mx - sx) < 40 and abs(my - sy) < 40:
                        switch['active'] = not switch['active']
                        
                        if switch['active']:
                            current_sequence.append(switch['id'])
                        else:
                            if switch['id'] in current_sequence:
                                current_sequence.remove(switch['id'])
        
        screen.fill(BLACK)
        
        draw_text("INTERRUPTORES", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 50)
        draw_text("Orden: 1-3-2-4", font_small, WHITE, SCREEN_WIDTH//2, 100)
        
        for switch in switches:
            x = switch['pos'][0]
            y = switch['pos'][1]
            if switch['active']:
                color = NEON_VIOLET
                intensity = 3
            else:
                color = DARK_BLUE
                intensity = 1
            draw_glowing_rect(x - 40, y - 40, 80, 80, color, intensity)
            draw_text(str(switch['id']), font_large, WHITE, x, y)
        
        seq_text = "-".join(map(str, current_sequence))
        draw_text("Secuencia: " + seq_text, font_small, NEON_BLUE, SCREEN_WIDTH//2, 500)
        
        if current_sequence == correct_sequence:
            draw_text("SISTEMA ACTIVADO!", font_medium, NEON_VIOLET, SCREEN_WIDTH//2, SCREEN_HEIGHT - 50)
            pygame.display.flip()
            pygame.time.wait(2000)
            return True
        
        pygame.display.flip()
        clock.tick(FPS)

def level5_sync():
    pulses = []
    target_y = SCREEN_HEIGHT // 2
    hit_zone = 50
    score = 0
    required_score = 10
    spawn_timer = 0
    spawn_interval = 1000
    
    running = True
    while running:
        dt = clock.get_time()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                hit = False
                i = 0
                while i < len(pulses):
                    pulse = pulses[i]
                    if abs(pulse['y'] - target_y) < hit_zone:
                        pulses.pop(i)
                        score = score + 1
                        hit = True
                        break
                    i = i + 1
        
        spawn_timer = spawn_timer + dt
        if spawn_timer > spawn_interval:
            pulses.append({'y': 0, 'speed': 3})
            spawn_timer = 0
        
        i = 0
        while i < len(pulses):
            pulses[i]['y'] = pulses[i]['y'] + pulses[i]['speed']
            if pulses[i]['y'] > SCREEN_HEIGHT:
                pulses.pop(i)
            else:
                i = i + 1
        
        screen.fill(BLACK)
        
        draw_text("SINCRONIZACION", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 50)
        draw_text("Puntos: " + str(score) + "/" + str(required_score), font_small, WHITE, SCREEN_WIDTH//2, 100)
        draw_text("Presiona ESPACIO", font_small, WHITE, SCREEN_WIDTH//2, 150)
        
        pygame.draw.line(screen, NEON_VIOLET, (100, target_y), (700, target_y), 5)
        pygame.draw.rect(screen, DARK_BLUE, (100, target_y - hit_zone, 600, hit_zone * 2), 1)
        
        for pulse in pulses:
            draw_glowing_circle(SCREEN_WIDTH//2, int(pulse['y']), 20, NEON_BLUE, 3)
        
        if score >= required_score:
            draw_text("MENTE SINCRONIZADA!", font_medium, NEON_VIOLET, SCREEN_WIDTH//2, SCREEN_HEIGHT - 50)
            pygame.display.flip()
            pygame.time.wait(2000)
            return True
        
        pygame.display.flip()
        clock.tick(FPS)

def final_screen():
    timer = 0
    particles = []
    stage = 0
    
    running = True
    while running and timer < 20000:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                stage = stage + 1
                timer = 0
                if stage > 6:
                    return True
        
        screen.fill(BLACK)
        
        if random.random() < 0.15:
            if random.random() < 0.5:
                pcolor = NEON_BLUE
            else:
                pcolor = NEON_VIOLET
            particles.append({
                'x': random.randint(0, SCREEN_WIDTH),
                'y': SCREEN_HEIGHT,
                'speed': random.randint(1, 4),
                'color': pcolor
            })
        
        i = 0
        while i < len(particles):
            p = particles[i]
            p['y'] = p['y'] - p['speed']
            if p['y'] < 0:
                particles.pop(i)
            else:
                pygame.draw.circle(screen, p['color'], (int(p['x']), int(p['y'])), 3)
                i = i + 1
        
        if stage == 0:
            draw_text("LO RECUERDO TODO", font_large, NEON_BLUE, SCREEN_WIDTH//2, 180)
            draw_text("Cada momento... cada rostro...", font_small, WHITE, SCREEN_WIDTH//2, 280)
            draw_text("Cada risa y cada lagrima", font_small, WHITE, SCREEN_WIDTH//2, 320)
            if timer > 1000:
                draw_text("Presiona cualquier tecla...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 500)
        
        elif stage == 1:
            draw_text("Mi nombre es Alex", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 180)
            draw_text("Tenia 24 anos cuando ocurrio", font_small, WHITE, SCREEN_WIDTH//2, 260)
            draw_text("Volvia a casa despues del trabajo", font_small, WHITE, SCREEN_WIDTH//2, 300)
            draw_text("Nunca vi venir ese auto...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 340)
            if timer > 1000:
                draw_text("Presiona cualquier tecla...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 500)
        
        elif stage == 2:
            draw_text("Desperte en el hospital", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 180)
            draw_text("Rodeado de extraños que decian conocerme", font_small, WHITE, SCREEN_WIDTH//2, 260)
            draw_text("Mi familia... mis amigos...", font_small, WHITE, SCREEN_WIDTH//2, 300)
            draw_text("No reconocia a nadie", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 340)
            if timer > 1000:
                draw_text("Presiona cualquier tecla...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 500)
        
        elif stage == 3:
            draw_text("Pero ahora...", font_large, NEON_BLUE, SCREEN_WIDTH//2, 160)
            draw_text("Veo el rostro de mi madre", font_small, WHITE, SCREEN_WIDTH//2, 250)
            draw_text("Escucho la voz de mi hermana", font_small, WHITE, SCREEN_WIDTH//2, 290)
            draw_text("Siento el abrazo de mis amigos", font_small, WHITE, SCREEN_WIDTH//2, 330)
            draw_text("Todo ha vuelto", font_medium, NEON_VIOLET, SCREEN_WIDTH//2, 390)
            if timer > 1000:
                draw_text("Presiona cualquier tecla...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 500)
        
        elif stage == 4:
            draw_text("Los fragmentos se unieron", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 200)
            draw_text("Las conexiones se repararon", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 250)
            draw_text("La oscuridad se disipo", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 300)
            draw_text("Y mi mente se sincronizo", font_medium, NEON_VIOLET, SCREEN_WIDTH//2, 350)
            if timer > 1000:
                draw_text("Presiona cualquier tecla...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 500)
        
        elif stage == 5:
            draw_text("Hoy comienza un nuevo capitulo", font_medium, NEON_BLUE, SCREEN_WIDTH//2, 200)
            draw_text("No como la persona que era antes", font_small, WHITE, SCREEN_WIDTH//2, 280)
            draw_text("Sino como alguien mas fuerte", font_small, WHITE, SCREEN_WIDTH//2, 320)
            draw_text("Alguien que lucho por regresar", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 360)
            if timer > 1000:
                draw_text("Presiona cualquier tecla...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 500)
        
        elif stage == 6:
            draw_text("SOY YO", font_large, NEON_BLUE, SCREEN_WIDTH//2, 200)
            draw_text("COMPLETO", font_large, NEON_VIOLET, SCREEN_WIDTH//2, 280)
            draw_text("VIVO", font_large, WHITE, SCREEN_WIDTH//2, 360)
            if timer > 1000:
                draw_text("Presiona cualquier tecla...", font_small, NEON_VIOLET, SCREEN_WIDTH//2, 500)
        
        pygame.display.flip()
        clock.tick(FPS)
        timer = timer + clock.get_time()
    
    screen.fill(BLACK)
    draw_text("NEON MIND", font_large, NEON_BLUE, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 100)
    draw_text("Un viaje de regreso a uno mismo", font_small, NEON_VIOLET, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 20)
    draw_text("Proyecto de Graduacion", font_medium, WHITE, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 50)
    draw_text("Gracias por jugar", font_small, NEON_VIOLET, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 120)
    pygame.display.flip()
    pygame.time.wait(5000)
    
    return True

def main():
    if not intro_screen():
        pygame.quit()
        return
    
    fade_transition()
    
    if not show_narrative("CAPITULO I: FRAGMENTOS|Los primeros recuerdos son confusos|Como pedazos rotos de un espejo|Debo unirlos... reconstruir las imagenes"):
        pygame.quit()
        return
    if not level1_fragments():
        pygame.quit()
        return
    if not show_narrative("Veo rostros... lugares...|Son borrosos pero estan ahi|Mi infancia... mi hogar...|Los fragmentos empiezan a tener forma"):
        pygame.quit()
        return
    
    fade_transition()
    
    if not show_narrative("CAPITULO II: CONEXIONES|Los recuerdos no estan solos|Estan conectados entre si|Cada momento lleva al siguiente|Debo encontrar el orden correcto"):
        pygame.quit()
        return
    if not level2_connections():
        pygame.quit()
        return
    if not show_narrative("Recuerdo el sonido de una voz|Risas... conversaciones...|Las personas que amaba|Las conexiones se restauran"):
        pygame.quit()
        return
    
    fade_transition()
    
    if not show_narrative("CAPITULO III: LA OSCURIDAD|Hay algo que no quiero recordar|Algo doloroso en las sombras|Pero debo enfrentarlo|Solo asi encontrare la luz"):
        pygame.quit()
        return
    if not level3_dark_maze():
        pygame.quit()
        return
    if not show_narrative("El accidente... lo veo todo ahora|La carretera mojada|Las luces cegadoras|Y luego... nada|Pero sobrevivi"):
        pygame.quit()
        return
    
    fade_transition()
    
    if not show_narrative("CAPITULO IV: RECONSTRUCCION|Mi mente esta despertando|Los sistemas vuelven a funcionar|Memoria... emocion... razon...|Cada pieza en su lugar"):
        pygame.quit()
        return
    if not level4_switches():
        pygame.quit()
        return
    if not show_narrative("Se quien soy|Se de donde vengo|Se lo que perdi|Y se que puedo recuperarlo"):
        pygame.quit()
        return
    
    fade_transition()
    
    if not show_narrative("CAPITULO V: SINCRONIZACION|Todo debe alinearse|Pasado y presente|Dolor y esperanza|Es el momento final"):
        pygame.quit()
        return
    if not level5_sync():
        pygame.quit()
        return
    
    fade_transition()
    
    final_screen()
    
    pygame.quit()

if __name__ == "__main__":
    main()
