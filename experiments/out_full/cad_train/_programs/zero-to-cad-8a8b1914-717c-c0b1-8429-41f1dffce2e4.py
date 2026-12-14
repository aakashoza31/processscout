import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
EDGE_CHAMFER = 1.0
CENTRAL_HOLE_DIA = 30.0
CENTRAL_FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 6.0
MOUNT_OFFSET = 10.0
RIB_LENGTH = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 8.0
SLOT_OFFSET = 5.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 6.0

plate = s3d.at(s3d.extrude("base plate", s3d.poly([(-49, -40), (49, -40), (50, -39), (50, 39), (49, 40), (-49, 40), (-50, 39), (-50, -39)]), PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_OFFSET, PLATE_WIDTH - 2 * MOUNT_OFFSET))
ribs = s3d.at(s3d.box("bottom ribs", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 1, PLATE_LENGTH - 2 * RIB_SPACING))
s3d.join(plate, ribs)
boss = s3d.at(s3d.cylinder("central boss", BOSS_DIA, BOSS_HEIGHT), z=RIB_HEIGHT)
slot = s3d.at(s3d.box("side slot tool", PLATE_THICKNESS, SLOT_WIDTH, SLOT_LENGTH), x=PLATE_THICKNESS / 2, y=-PLATE_WIDTH / 2 + SLOT_OFFSET, z=RIB_HEIGHT)
s3d.cut(plate, slot)