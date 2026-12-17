"""
Tema visual Synthwave/Cyberpunk de Alta Legibilidad para CyberKernel RPG.
Diseñado para máxima claridad tipográfica, alto contraste y eliminación de artefactos
visuales que dificulten la lectura en pantallas modernas.
"""
import pygame

# Paleta de colores Neón de Alto Contraste
DARK_BG = (12, 16, 30)          # Fondo oscuro limpio y sólido
PANEL_BG = (20, 26, 48)         # Fondo de tarjeta/panel con buen contraste
PANEL_BORDER = (0, 200, 240)    # Borde cian definido
CYAN = (0, 240, 255)            # Cian brillante
MAGENTA = (255, 64, 160)        # Magenta claro y legible
NEON_GREEN = (46, 235, 110)     # Verde esmeralda legible
NEON_YELLOW = (255, 220, 40)    # Amarillo brillante
NEON_ORANGE = (255, 140, 40)    # Naranja cálido
TEXT_WHITE = (255, 255, 255)    # Blanco puro de máximo contraste
TEXT_MUTED = (160, 180, 215)    # Azul grisáceo legible, no oscuro
RED_ALERT = (255, 70, 85)       # Rojo alerta brillante
BLUE_SHIELD = (70, 170, 255)    # Azul blindaje

def get_fonts():
    """
    Retorna fuentes tipográficas nativas de Windows de alta legibilidad
    (Segoe UI para elementos de interfaz y Consolas Bold para código/terminal).
    """
    # Intentar Segoe UI / Arial para UI limpia, y Consolas para código
    try:
        title_font = pygame.font.SysFont("Segoe UI", 26, bold=True)
        main_font = pygame.font.SysFont("Segoe UI", 16, bold=True)
        code_font = pygame.font.SysFont("Consolas", 16, bold=True)
        small_font = pygame.font.SysFont("Segoe UI", 13, bold=True)
    except:
        title_font = pygame.font.Font(None, 28)
        main_font = pygame.font.Font(None, 20)
        code_font = pygame.font.Font(None, 18)
        small_font = pygame.font.Font(None, 15)

    return title_font, main_font, code_font, small_font

def draw_cyber_grid(surface, time_ms=0):
    """Fondo ambiental limpio con cuadrícula suave de bajo impacto visual para no competir con el texto."""
    w, h = surface.get_size()
    surface.fill(DARK_BG)
    grid_color = (20, 26, 46)
    step = 48
    
    # Líneas verticales estáticas suaves
    for x in range(0, w, step):
        pygame.draw.line(surface, grid_color, (x, 0), (x, h), 1)
    # Líneas horizontales estáticas suaves
    for y in range(0, h, step):
        pygame.draw.line(surface, grid_color, (0, y), (w, y), 1)

def draw_panel(surface, rect, border_color=CYAN, bg_color=PANEL_BG, border_width=2, radius=4):
    """Dibuja un panel sólido, nítido y con bordes suaves de alta legibilidad."""
    r = pygame.Rect(rect)
    pygame.draw.rect(surface, bg_color, r, border_radius=radius)
    pygame.draw.rect(surface, border_color, r, border_width, border_radius=radius)

def draw_bar(surface, x, y, width, height, current, max_val, fg_color=NEON_GREEN, bg_color=(32, 40, 70), label=""):
    """Dibuja una barra de estado con texto nítido y centrado."""
    r = pygame.Rect(x, y, width, height)
    pygame.draw.rect(surface, bg_color, r, border_radius=3)
    ratio = max(0.0, min(1.0, current / max(1, max_val)))
    fill_w = int(width * ratio)
    if fill_w > 0:
        pygame.draw.rect(surface, fg_color, (x, y, fill_w, height), border_radius=3)
    pygame.draw.rect(surface, (100, 130, 180), r, 1, border_radius=3)
    
    if label:
        try:
            font = pygame.font.SysFont("Segoe UI", 12, bold=True)
        except:
            font = pygame.font.Font(None, 14)
        
        txt_str = f"{label}: {int(current)}/{int(max_val)}"
        txt = font.render(txt_str, True, TEXT_WHITE)
        # Sombra sutil para lectura perfecta
        shadow = font.render(txt_str, True, (0, 0, 0))
        surface.blit(shadow, (x + 9, y + (height - txt.get_height()) // 2 + 1))
        surface.blit(txt, (x + 8, y + (height - txt.get_height()) // 2))

def draw_button(surface, rect, text, font, is_hovered=False, base_color=CYAN, radius=5):
    """Dibuja un botón con alto contraste y texto perfectamente legible."""
    r = pygame.Rect(rect)
    bg = (36, 48, 88) if is_hovered else (24, 32, 58)
    border = NEON_YELLOW if is_hovered else base_color
    pygame.draw.rect(surface, bg, r, border_radius=radius)
    pygame.draw.rect(surface, border, r, 2 if not is_hovered else 3, border_radius=radius)
    
    txt_col = TEXT_WHITE if not is_hovered else NEON_YELLOW
    txt_surf = font.render(text, True, txt_col)
    t_rect = txt_surf.get_rect(center=r.center)
    surface.blit(txt_surf, t_rect)
    return r

def draw_scanlines(surface):
    """
    Función desactivada deliberadamente:
    Las scanlines generaban rayas negras que destruían la legibilidad del texto en pantalla.
    Se mantiene vacía por compatibilidad sin perjudicar la visión.
    """
    pass
