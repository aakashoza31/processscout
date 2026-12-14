import sand3d as s3d

WIDTH = 134
DEPTH = 10
HEIGHT = 82
UPRIGHT_WIDTH = 38
UPRIGHT_OFFSET = -28
WALL = 3
RAIL_HEIGHT = 3
RAIL_DEPTH = 3

rail = s3d.box("rail", WIDTH, RAIL_DEPTH, RAIL_HEIGHT)
upright = s3d.extrude("upright", s3d.rect(UPRIGHT_WIDTH, DEPTH), HEIGHT - RAIL_HEIGHT)
upright = s3d.at(upright, x=UPRIGHT_OFFSET, z=RAIL_HEIGHT)
opening = s3d.extrude("opening", s3d.rect(UPRIGHT_WIDTH - 2 * WALL, DEPTH - 2 * WALL), HEIGHT - RAIL_HEIGHT)
opening = s3d.at(opening, x=UPRIGHT_OFFSET, z=RAIL_HEIGHT)
s3d.cut(upright, opening)
s3d.join(rail, upright)
