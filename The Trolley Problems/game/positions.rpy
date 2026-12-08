transform bg_full:
    anchor (0.5, 0.5)
    xpos 0.5
    ypos 0.5
    xsize config.screen_width
    ysize config.screen_height

# Placing the trolley on the upper/curved track
transform train_idle:
    anchor (0.5, 0.5)
    zoom 0.65
    xpos 0.2 ypos 0.23

transform train_upper:
    anchor (0.5, 0.5)
    zoom 0.65
    xpos 0.2 ypos 0.23
    # 1. Move to the track split/intersection
    ease 0.6 xpos 0.42 ypos 0.36
    # 2. Follow the curve of the upper track
    ease 0.5 xpos 0.63 ypos 0.39
    # 3. Roll through and past the single figure (higher = smaller ypos, further right = larger xpos)
    ease 0.7 xpos 0.94 ypos 0.57 zoom 0.70

# Placing the trolley on the lower/straight track
transform train_lower:
    anchor (0.5, 0.5)
    zoom 0.65
    xpos 0.2 ypos 0.25
    ease 1.0 xpos 0.92 ypos 0.86 zoom 0.72

transform mainhoe_pos:
    anchor (0.5, 0.5)
    zoom 0.85
    xpos 0.6
    ypos 0.76

transform sidehoe_pos:
    anchor (0.5, 0.5)
    zoom 0.85
    xpos 0.7
    ypos 0.58

transform mainsplat_pos:
    anchor (0.5, 0.5)
    zoom 0.85
    xpos 0.7
    ypos 0.78

transform sidesplat_pos:
    anchor (0.5, 0.5)
    zoom 0.85
    xpos 0.8
    ypos 0.6

transform tiktok_pos:
    anchor (0.5, 0.5)
    zoom 0.55
    xpos 0.67
    ypos 0.69

transform puppy_pos:
    anchor (0.5, 0.5)
    zoom 0.2
    xpos 0.8
    ypos 0.51

transform system_pos:
    anchor (0.5, 0.5)
    zoom 0.25
    xpos 0.85
    ypos 0.55

transform rosen_pos:
    anchor (0.5, 0.5)
    zoom 0.15
    xpos 0.7
    ypos 0.68