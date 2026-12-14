import sand3d as s3d

WIDTH = 70.0
DEPTH = 30.0
HEIGHT = 12.0
WALL = 2.0
VENT_RADIUS = 5.0
VENT_DEPTH = 8.0
LATCH_WIDTH = 10.0
LATCH_HEIGHT = 8.0
LATCH_THICKNESS = 3.0
SWEEP_RADIUS = 1.5
CHAMFER = 0.5
SIDE_HOLE_OFFSET = 15.0
SIDE_HOLE_DIA = 3.0
SIDE_HOLE_DEPTH = 10.0

base = s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, r=SWEEP_RADIUS), HEIGHT)
base = s3d.at(base, y=4)
s3d.chamfer(base, CHAMFER, edges="bottom")
s3d.hole(base, VENT_RADIUS * 2, depth=VENT_DEPTH, on=s3d.Frame((0, 4, HEIGHT)))
latch = s3d.box("Latch", LATCH_THICKNESS, LATCH_WIDTH, LATCH_HEIGHT)
latch = s3d.at(latch, x=WIDTH / 2 - WALL - LATCH_THICKNESS / 2, y=-DEPTH / 2 + WALL - LATCH_WIDTH / 2 + 4, z=HEIGHT / 2)
s3d.join(base, latch)