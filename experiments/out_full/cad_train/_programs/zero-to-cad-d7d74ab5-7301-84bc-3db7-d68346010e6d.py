import sand3d as s3d

WIDTH = 80
HEIGHT = 50
DEPTH = 12
WALL = 4
FILLET_RADIUS = 2
CHAMFER = 1
COUNT = 4
RIB_WIDTH = 6
RIB_HEIGHT = 10
SPACING = 12
OFFSET = 8
DIAMETER = 6
ROWS = 2
COLS = 3
SPACING_X = 30
SPACING_Y = 20
OFFSET_X = 0
OFFSET_Y = 0

INNER_WIDTH = WIDTH - 2 * WALL
INNER_HEIGHT = HEIGHT - 2 * WALL
INNER_DEPTH = DEPTH - 2 * WALL

base = s3d.extrude("Bracket", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER), DEPTH)
s3d.fillet(base, FILLET_RADIUS, edges="bottom")
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(INNER_WIDTH, INNER_HEIGHT, chamfer=CHAMFER), INNER_DEPTH), z=WALL)
s3d.cut(base, cavity)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), DEPTH), on=s3d.grid(COUNT, 1, SPACING).move(x=-WIDTH / 2 + OFFSET + RIB_WIDTH / 2 + 10), z=DEPTH)
s3d.join(base, ribs)
s3d.hole(base, DIAMETER, on=s3d.grid(COLS, ROWS, SPACING_X, SPACING_Y).move(x=OFFSET_X, y=OFFSET_Y))