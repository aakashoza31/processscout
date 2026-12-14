import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
WEB_THICKNESS = 5.0
FILLET_RADIUS = 0.8
CHAMFER_DIST = 0.3
RIB_HEIGHT = 8.0
RIB_THICKNESS = 2.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0

plate = s3d.extrude("Parametric plate", s3d.rect(LENGTH, WIDTH), WEB_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, LENGTH - 2 * HOLE_OFFSET_X, WIDTH - 2 * HOLE_OFFSET_Y))
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=WEB_THICKNESS)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.fillet(plate, FILLET_RADIUS, edges="top")