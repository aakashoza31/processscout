import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
EDGE_CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_EDGE_OFFSET = 10.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 5.0
TAB_WIDTH = 25.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 3.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(4, 1, (PLATE_LENGTH - 2 * HOLE_EDGE_OFFSET) / 3).move(y=-PLATE_WIDTH / 2 + HOLE_EDGE_OFFSET))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_WIDTH - 2 * EDGE_CHAMFER, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING).move(x=-RIB_SPACING / 6))
s3d.join(plate, ribs)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
tab = s3d.at(s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=PLATE_LENGTH / 2 - TAB_THICKNESS / 2)
s3d.join(plate, tab)