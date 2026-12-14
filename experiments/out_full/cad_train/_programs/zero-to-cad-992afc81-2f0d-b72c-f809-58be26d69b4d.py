import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 6.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET_X = 35.0
MOUNT_HOLE_OFFSET_Y = 30.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 2.0
THROUGH_HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 0.8
FILLET_RADIUS = 0.5

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, SLOT_WIDTH, on=(0, 0), depth=PLATE_THICKNESS)
# The source slot is elongated along X; use its capsule-like outline.
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all", angle=45)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, THROUGH_HOLE_DIAMETER, depth=BOSS_HEIGHT, on=(0, 0))
s3d.hole(plate, THROUGH_HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=(0, 0))
s3d.soften(plate, FILLET_RADIUS, angle=45)