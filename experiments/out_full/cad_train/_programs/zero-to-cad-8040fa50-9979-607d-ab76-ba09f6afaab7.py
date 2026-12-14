import sand3d as s3d

LENGTH = 80.0
WIDTH = 60.0
HEIGHT = 8.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.5
LATCH_TAB_WIDTH = 20.0
LATCH_TAB_HEIGHT = 6.0
LATCH_TAB_THICKNESS = 3.0
LATCH_SLOT_WIDTH = 22.0
LATCH_SLOT_DEPTH = 4.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 15.0
HOLE_OFFSET_Y = 15.0

base = s3d.at(s3d.box("Enclosure", LENGTH, WIDTH, HEIGHT), z=HEIGHT / 2)
s3d.fillet(base, FILLET_RADIUS, edges="side")
cavity = s3d.at(s3d.box("Interior cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, HEIGHT), z=WALL_THICKNESS)
s3d.cut(base, cavity)
s3d.chamfer(base, CHAMFER_DIST, edges="bottom")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, LENGTH - 2 * HOLE_OFFSET_X, WIDTH - 2 * HOLE_OFFSET_Y))
slot = s3d.at(s3d.box("Latch slot", LATCH_SLOT_WIDTH, LATCH_SLOT_DEPTH, LATCH_SLOT_DEPTH), x=0, y=WIDTH / 2 - LATCH_SLOT_DEPTH / 2, z=HEIGHT / 2)
s3d.cut(base, slot)
tab = s3d.at(s3d.box("Latch tab", LATCH_TAB_WIDTH, LATCH_TAB_HEIGHT, LATCH_TAB_THICKNESS), x=LATCH_SLOT_WIDTH / 2 + LATCH_TAB_THICKNESS / 2, y=WIDTH / 2 + LATCH_TAB_HEIGHT / 2, z=HEIGHT / 2 + HEIGHT / 2 - LATCH_TAB_HEIGHT / 2)
s3d.fillet(tab, FILLET_RADIUS / 2)
s3d.join(base, tab)