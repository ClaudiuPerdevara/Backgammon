import os

class Theme:
    # culori
    background_color = (38, 42, 48)
    dot_color = (48, 53, 60)
    triangle_color_white = (255, 255, 255, 40)
    triangle_color_black = (0, 0, 0, 80)
    bar_color = (255, 255, 255, 24)
    number_color = (225, 228, 232, 180)
    checker_white_color = (244, 238, 224)
    checker_white_edge = (192, 184, 166)
    checker_black_color = (232, 98, 82)
    checker_black_edge = (168, 62, 52)
    selection_color = (255, 215, 90)

    # zaruri
    dice_size = 56
    dice_gap = 16
    dice_corner_radius = 10
    dice_color = (240, 238, 232)
    dice_pip_color = (30, 32, 36)

    # netezire margini
    smooth_scale = 4

    # punctulete
    dot_spacing = 14
    dot_radius = 1

    # zona de joc
    play_area_height = 800
    checker_radius = 32

    # triunghiuri
    tr_width = 110
    tr_gap = 4
    tr_height = 360

    # bara
    bar_width = 64
    bar_margin = 12
    bar_corner_radius = 10

    # numere
    number_font_path = os.path.join('assets', 'fonts', 'Poppins-SemiBold.ttf')
    number_font_size = 20
    number_offset = 22

    #highlight destinatii
    target_color = (255, 215, 90, 110)

    #buton switch
    button_width = 110
    button_height = 40
    button_gap = 14
    button_corner_radius = 12
    button_color = (255, 255, 255, 30)
    button_text_color = (225, 228, 232)