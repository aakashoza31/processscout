import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 6.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_SPACING_X = 40.0
SLOT_SPACING_Y = 40.0
CHAMFER = 1.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
cutter = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, chamfer=CHAMFER), PLATE_THICKNESS * 2, both=True)
cutters = s3d.at(cutter, on=s3d.grid(2, 2, SLOT_SPACING_X, SLOT_SPACING_Y), z=PLATE_THICKNESS / 2)
s3d.cut(plate, cutters)