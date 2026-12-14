import sand3d as s3d

FLANGE_SIZE = 80.0
FLANGE_THICKNESS = 10.0
BOSS_SIZE = 30.0
BOSS_HEIGHT = 8.0
BOSS_CHAMFER = 0.5
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_ROWS = 2
HOLE_COLUMNS = 2
HOLE_DEPTH = 5.0
HOLE_MARGIN = 5.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 8.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 4.0
RIB_MARGIN = 10.0

flange = s3d.at(s3d.box("flange", FLANGE_SIZE, FLANGE_SIZE, FLANGE_THICKNESS), z=RIB_HEIGHT)
boss = s3d.at(s3d.extrude("boss", s3d.rect(BOSS_SIZE, BOSS_SIZE), BOSS_HEIGHT), z=RIB_HEIGHT + FLANGE_THICKNESS)
s3d.chamfer(boss, BOSS_CHAMFER, edges="top")
rib_x = s3d.at(s3d.box("rib x", FLANGE_SIZE - 2 * RIB_MARGIN, RIB_WIDTH, RIB_HEIGHT), z=0)
rib_y = s3d.at(s3d.box("rib y", RIB_WIDTH, FLANGE_SIZE - 2 * RIB_MARGIN, RIB_HEIGHT), z=0)
s3d.join(flange, boss, rib_x, rib_y)
s3d.hole(flange, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(z=RIB_HEIGHT + FLANGE_THICKNESS + BOSS_HEIGHT))
corner_offset = FLANGE_SIZE / 2 - MOUNT_HOLE_OFFSET
s3d.hole(flange, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * corner_offset, 2 * corner_offset))