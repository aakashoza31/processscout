import sand3d as s3d
LENGTH = 80
WIDTH = 30
HEIGHT = 10
WALL_THICKNESS = 2
OPENING_RADIUS = WIDTH / 2 - WALL_THICKNESS
RELIEF_WIDTH = 10
RELIEF_DEPTH = 5
RELIEF_EXTRUDE = WALL_THICKNESS + 0.5
HOLE_DIA = 5
HOLE_SPACING = 20
HOLE_OFFSET = 15
CHAMFER_SIZE = 1
base = s3d.box("Base", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("Cavity tool", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, cavity)
opening = s3d.at(s3d.cylinder("Opening tool", 2 * OPENING_RADIUS, WIDTH + 2), x=LENGTH / 2 - WALL_THICKNESS, y=0, rx=90)
s3d.cut(base, opening)
relief = s3d.at(s3d.box("Relief tool", RELIEF_WIDTH, RELIEF_EXTRUDE, RELIEF_DEPTH), x=-LENGTH / 2 + WALL_THICKNESS, y=-RELIEF_EXTRUDE / 2, z=-RELIEF_DEPTH / 2)
s3d.cut(base, relief)
s3d.hole(base, HOLE_DIA, on=s3d.grid(3, 1, HOLE_SPACING).move(x=-LENGTH / 2 + HOLE_OFFSET))
s3d.chamfer(base, CHAMFER_SIZE)