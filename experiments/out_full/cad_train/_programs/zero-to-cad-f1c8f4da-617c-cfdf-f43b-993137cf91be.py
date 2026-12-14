import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 8.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 25.0
HOLE_ROWS = 3
HOLE_COLS = 3
STAGGER_OFFSET = HOLE_SPACING_X / 2.0
EDGE_CHAMFER = 1.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
long_rib = s3d.box("longitudinal rib", RIB_WIDTH, PLATE_WIDTH - 2 * RIB_THICKNESS, RIB_THICKNESS)
long_rib = s3d.at(long_rib, z=PLATE_THICKNESS)
long_rib = s3d.at(long_rib, on=s3d.grid(4, 1, RIB_SPACING))
s3d.join(plate, long_rib)
trans_rib = s3d.box("transverse rib", PLATE_LENGTH - 2 * RIB_THICKNESS, RIB_WIDTH, RIB_THICKNESS)
trans_rib = s3d.at(trans_rib, z=PLATE_THICKNESS)
trans_rib = s3d.at(trans_rib, on=s3d.grid(1, 3, 0, RIB_SPACING))
s3d.join(plate, trans_rib)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, 1, HOLE_SPACING_X).move(x=HOLE_SPACING_X / 3, y=-PLATE_WIDTH / 2 + HOLE_SPACING_Y))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, 1, HOLE_SPACING_X).move(x=HOLE_SPACING_X / 3 + STAGGER_OFFSET, y=-PLATE_WIDTH / 2 + 2 * HOLE_SPACING_Y))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, 1, HOLE_SPACING_X).move(x=HOLE_SPACING_X / 3, y=-PLATE_WIDTH / 2 + 3 * HOLE_SPACING_Y))