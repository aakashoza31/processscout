import sand3d as s3d

WIDTH = 50.0
HEIGHT = 50.0
LENGTH = 50.0
CORNER_RADIUS = 20.0
WALL_THICKNESS = 2.5

outer = s3d.extrude("ShelledRoundedExtrusion", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), LENGTH)
inner = s3d.extrude("inner cavity", s3d.rect(WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS, r=CORNER_RADIUS - WALL_THICKNESS), LENGTH)
opening = s3d.box("bottom opening", WIDTH - 2 * CORNER_RADIUS, WALL_THICKNESS, LENGTH)
opening = s3d.at(opening, y=-HEIGHT / 2 + WALL_THICKNESS / 2)
s3d.cut(outer, inner, opening)
