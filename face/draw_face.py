import pygame

def bezier_point(p0, p1, p2, p3, t):
    u = 1 - t
    x = u**3 * p0[0] + 3 * u**2 * t * p1[0] + 3 * u * t**2 * p2[0] + t**3 * p3[0]
    y = u**3 * p0[1] + 3 * u**2 * t * p1[1] + 3 * u * t**2 * p2[1] + t**3 * p3[1]
    return (x, y)

def draw_curve(screen, p0, p1, p2, p3, width, color):
    for i in range(101):
        point = bezier_point(p0, p1, p2, p3, i / 100)
        pygame.draw.circle(screen, color, point, width / 2)

def draw_eyes(screen, face, openness):
    for name in ["left_eye", "right_eye", "left_pupil", "right_pupil", "left_eye_highlight", "right_eye_highlight"]:
        if name in face:
            if face[name]["type"] == "circle":
                eye_y = face["left_eye"]["center"][1]
                part = face[name]
                cx, cy = part["center"]
                radius = part["radius"]
                new_cy = eye_y + (cy - eye_y) * openness
                pygame.draw.ellipse(screen, part["color"], (cx-radius, new_cy - radius * openness, 2*radius, 2*radius*openness))

def draw_brows(screen, face):
    if "left_brow" in face:
        if face["left_brow"]["type"] == "curve":
            draw_curve(screen, *face["left_brow"]["points"], face["left_brow"]["width"], face["left_brow"]["color"])
    if "right_brow" in face:
        if face["right_brow"]["type"] == "curve":
            draw_curve(screen, *face["right_brow"]["points"], face["right_brow"]["width"], face["right_brow"]["color"])

def draw_mouth(screen, face):
    if "mouth" in face:
        if face["mouth"]["type"] == "curve":
            draw_curve(screen, *face["mouth"]["points"], face["mouth"]["width"], face["mouth"]["color"])
        if face["mouth"]["type"] == "circle":
            pygame.draw.circle(screen, face["mouth"]["color"], face["mouth"]["center"], face["mouth"]["radius"])
        if face["mouth"]["type"] == "open":
            pygame.draw.rect(screen, face["mouth"]["color"], face["mouth"]["outer"], border_radius=face["mouth"]["outer_radius"])
            pygame.draw.rect(screen, face["mouth"]["inner_color"], face["mouth"]["inner"], border_radius=face["mouth"]["inner_radius"])

def draw_face(screen, face, openness):
    screen.fill(face["bg_color"])
    draw_eyes(screen, face, openness)
    draw_brows(screen, face)
    draw_mouth(screen, face)
