# -*- coding: utf-8 -*-
"""Простое игровое меню — работает локально и в браузере (pygbag)."""

import asyncio

import pygame

# --- Настройки ---
WIDTH, HEIGHT = 800, 600
FPS = 60

BG = (18, 22, 38)
ACCENT = (88, 166, 255)
ACCENT_HOVER = (120, 190, 255)
TEXT = (240, 244, 255)
SUBTEXT = (160, 170, 200)
PANEL = (28, 34, 58)

STATE_MENU = "menu"
STATE_GAME = "game"
STATE_SETTINGS = "settings"


class Button:
    def __init__(self, rect, label, font):
        self.rect = pygame.Rect(rect)
        self.label = label
        self.font = font
        self.hovered = False

    def handle(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True
        return False

    def draw(self, surface):
        color = ACCENT_HOVER if self.hovered else ACCENT
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        text = self.font.render(self.label, True, TEXT)
        text_rect = text.get_rect(center=self.rect.center)
        surface.blit(text, text_rect)


def make_font(size, bold=False):
    return pygame.font.SysFont("segoeui,arial,dejavusans", size, bold=bold)


async def main():
    pygame.init()
    pygame.display.set_caption("Игра — меню")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    title_font = make_font(56, bold=True)
    btn_font = make_font(28)
    info_font = make_font(22)

    cx = WIDTH // 2
    btn_w, btn_h, gap = 280, 52, 16
    y0 = 280
    buttons = {
        "play": Button((cx - btn_w // 2, y0, btn_w, btn_h), "Играть", btn_font),
        "settings": Button(
            (cx - btn_w // 2, y0 + btn_h + gap, btn_w, btn_h), "Настройки", btn_font
        ),
        "quit": Button(
            (cx - btn_w // 2, y0 + 2 * (btn_h + gap), btn_w, btn_h), "Выход", btn_font
        ),
    }

    state = STATE_MENU
    sound_on = True
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            if state == STATE_MENU:
                if buttons["play"].handle(event):
                    state = STATE_GAME
                elif buttons["settings"].handle(event):
                    state = STATE_SETTINGS
                elif buttons["quit"].handle(event):
                    running = False

            elif state == STATE_GAME:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    state = STATE_MENU

            elif state == STATE_SETTINGS:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        state = STATE_MENU
                    elif event.key == pygame.K_s:
                        sound_on = not sound_on
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    back_rect = pygame.Rect(cx - 120, HEIGHT - 90, 240, 48)
                    if back_rect.collidepoint(event.pos):
                        state = STATE_MENU

        screen.fill(BG)

        if state == STATE_MENU:
            title = title_font.render("МОЯ ИГРА", True, TEXT)
            screen.blit(title, title.get_rect(center=(cx, 120)))
            hint = info_font.render("Выберите пункт меню", True, SUBTEXT)
            screen.blit(hint, hint.get_rect(center=(cx, 200)))
            for btn in buttons.values():
                btn.draw(screen)

        elif state == STATE_GAME:
            panel = pygame.Rect(80, 80, WIDTH - 160, HEIGHT - 160)
            pygame.draw.rect(screen, PANEL, panel, border_radius=16)
            label = title_font.render("Игра!", True, ACCENT)
            screen.blit(label, label.get_rect(center=(cx, HEIGHT // 2 - 40)))
            tip = info_font.render("ESC — вернуться в меню", True, SUBTEXT)
            screen.blit(tip, tip.get_rect(center=(cx, HEIGHT // 2 + 30)))

        elif state == STATE_SETTINGS:
            panel = pygame.Rect(80, 80, WIDTH - 160, HEIGHT - 160)
            pygame.draw.rect(screen, PANEL, panel, border_radius=16)
            head = title_font.render("Настройки", True, TEXT)
            screen.blit(head, head.get_rect(center=(cx, 160)))
            snd = "вкл" if sound_on else "выкл"
            line = info_font.render(f"Звук: {snd}  (клавиша S)", True, SUBTEXT)
            screen.blit(line, line.get_rect(center=(cx, HEIGHT // 2)))
            back = pygame.Rect(cx - 120, HEIGHT - 90, 240, 48)
            pygame.draw.rect(screen, ACCENT, back, border_radius=10)
            back_txt = btn_font.render("Назад", True, TEXT)
            screen.blit(back_txt, back_txt.get_rect(center=back.center))

        pygame.display.flip()
        await asyncio.sleep(0)
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())
