import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
RECESS_SIZE = 30.0
RECESS_DEPTH = 4.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
SLOT_CLEARANCE = 5.0
FILLET_RADIUS = 4.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 5.0
MOUNT_PADDING = 12.0
BOSS_DIA = 15.0
BOSS_HEIGHT = 5.0
CBORE_DIAMETER = 6.0
CBORE_DEPTH = 2.0

slot_center_offset = PLATE_LENGTH / 2 - SLOT_WIDTH / 2 - SLOT_CLEARANCE
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.at(plate, z=BOSS_HEIGHT)
slots = s3d.at(s3d.box("slot cutters", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS + BOSS_HEIGHT + 2 * CHAMFER_SIZE), x=-slot_center_offset)
slot_pair = s3d.at(s3d.copy(slots), x=slot_center_offset)
s3d.cut(plate, slots, slot_pair)
s3d.pocket(plate, s3d.rect(RECESS_SIZE, RECESS_SIZE), depth=RECESS_DEPTH, on=plate.face("top"))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - MOUNT_PADDING, PLATE_WIDTH - MOUNT_PADDING))
boss = s3d.at(s3d.cylinder("underside boss", BOSS_DIA, BOSS_HEIGHT), z=0)
s3d.join(plate, boss)
s3d.hole(plate, CBORE_DIAMETER, on=(0, 0))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")