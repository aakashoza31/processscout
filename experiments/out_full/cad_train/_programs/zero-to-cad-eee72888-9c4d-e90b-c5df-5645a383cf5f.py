import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CHAMFER_DISTANCE = 1.5
KEYWAY_WIDTH = 12.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
BOSS_OFFSET_X = 30.0
MOUNTING_HOLE_DIAMETER = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
FRAME_SLOT_WIDTH = 8.0
FRAME_SLOT_LENGTH = 30.0
FRAME_SLOT_DEPTH = 3.0

plate = s3d.at(s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(plate, CHAMFER_DISTANCE)
keyway = s3d.at(s3d.extrude("Keyway cutter", s3d.rect(KEYWAY_WIDTH, PLATE_WIDTH - 2 * CHAMFER_DISTANCE), PLATE_THICKNESS + 2 * CHAMFER_DISTANCE), z=RIB_HEIGHT - CHAMFER_DISTANCE)
s3d.cut(plate, keyway)
bosses = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), on=s3d.ring(2, BOSS_OFFSET_X), z=RIB_HEIGHT + PLATE_THICKNESS)
s3d.join(plate, bosses)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, depth=PLATE_THICKNESS + BOSS_HEIGHT + 2 * CHAMFER_DISTANCE, on=s3d.ring(2, BOSS_OFFSET_X).move(z=RIB_HEIGHT + PLATE_THICKNESS + BOSS_HEIGHT))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, PLATE_WIDTH - 2 * CHAMFER_DISTANCE, RIB_HEIGHT), x=0)
s3d.join(plate, s3d.at(s3d.copy(ribs), x=-PLATE_LENGTH / 4), s3d.at(ribs, x=PLATE_LENGTH / 4))
slot_x = PLATE_LENGTH / 2 - CHAMFER_DISTANCE - FRAME_SLOT_WIDTH / 2
s3d.pocket(plate, s3d.rect(FRAME_SLOT_WIDTH, FRAME_SLOT_LENGTH), depth=FRAME_SLOT_DEPTH, on=plate.face("top").move(x=-slot_x))
s3d.pocket(plate, s3d.rect(FRAME_SLOT_WIDTH, FRAME_SLOT_LENGTH), depth=FRAME_SLOT_DEPTH, on=plate.face("top").move(x=slot_x))