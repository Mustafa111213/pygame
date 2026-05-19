# -*- coding: utf-8 -*-
"""Сохраняет скриншоты экранов для README (запускать один раз локально)."""

import os

import pygame

from main import (
    ACCENT,
    BG,
    HEIGHT,
    PANEL,
    SUBTEXT,
    TEXT,
    WIDTH,
    Button,
    make_font,
)

DOCS = os.path.join(os.path.dirname(__file__), "docs")


def draw_menu(screen, buttons, title_font, info_font, cx):
    screen.fill(BG)
    title = title_font.render("МОЯ ИГРА", True, TEXT)
    screen.blit(title, title.get_rect(center=(cx, 120)))
    hint = info_font.render("Выберите пункт меню", True, SUBTEXT)
    screen.blit(hint, hint.get_rect(center=(cx, 200)))
    for btn in buttons.values():
        btn.draw(screen)


def draw_game(screen, title_font, info_font, cx):
    screen.fill(BG)
    panel = pygame.Rect(80, 80, WIDTH - 160, HEIGHT - 160)
    pygame.draw.rect(screen, PANEL, panel, border_radius=16)
    label = title_font.render("Игра!", True, ACCENT)
    screen.blit(label, label.get_rect(center=(cx, HEIGHT // 2 - 40)))
    tip = info_font.render("ESC — вернуться в меню", True, SUBTEXT)
    screen.blit(tip, tip.get_rect(center=(cx, HEIGHT // 2 + 30)))


def draw_settings(screen, title_font, info_font, btn_font, cx, sound_on):
    screen.fill(BG)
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


def main():
    os.makedirs(DOCS, exist_ok=True)
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))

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

    draw_menu(screen, buttons, title_font, info_font, cx)
    pygame.image.save(screen, os.path.join(DOCS, "01_menu.png"))

    buttons["play"].hovered = True
    draw_menu(screen, buttons, title_font, info_font, cx)
    pygame.image.save(screen, os.path.join(DOCS, "02_menu_hover.png"))
    buttons["play"].hovered = False

    draw_game(screen, title_font, info_font, cx)
    pygame.image.save(screen, os.path.join(DOCS, "03_game.png"))

    draw_settings(screen, title_font, info_font, btn_font, cx, sound_on=True)
    pygame.image.save(screen, os.path.join(DOCS, "04_settings_on.png"))

    draw_settings(screen, title_font, info_font, btn_font, cx, sound_on=False)
    pygame.image.save(screen, os.path.join(DOCS, "05_settings_off.png"))

    pygame.quit()
    print("Screenshots saved to", DOCS)


if __name__ == "__main__":
    main()
