import sand3d as s3d

BASE_RADIUS = 30.0
SHOULDER_RADIUS = 45.0
OUTER_RADIUS = 55.0
BASE_HEIGHT = 20.0
STEP_HEIGHT = 10.0
TOP_PLATE_THICKNESS = 5.0
TOP_PLATE_WIDTH = 40.0
TOP_PLATE_LENGTH = 60.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 30.0
HOLE_COUNT = 8
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_OFFSET = 10.0
POCKET_WIDTH = 10.0
POCKET_HEIGHT = 8.0
POCKET_DEPTH = 5.0

body = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_HEIGHT)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_RADIUS * 2, STEP_HEIGHT), z=BASE_HEIGHT)
disc = s3d.at(s3d.cylinder("UpperDisc", OUTER_RADIUS * 2, TOP_PLATE_THICKNESS), z=BASE_HEIGHT + STEP_HEIGHT)
s3d.join(body, shoulder, disc)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))
pocket_x = OUTER_RADIUS - POCKET_WIDTH / 2 - 2.0
pocket = s3d.at(s3d.box("PocketCutter", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH), x=pocket_x, y=0, z=BASE_HEIGHT + STEP_HEIGHT / 2)
s3d.cut(body, pocket)
plate_profile = s3d.rect(TOP_PLATE_WIDTH, TOP_PLATE_LENGTH)
plate = s3d.extrude("TopPlate", plate_profile, TOP_PLATE_THICKNESS - CHAMFER_SIZE, on=s3d.Frame((0, 0, BASE_HEIGHT + STEP_HEIGHT + TOP_PLATE_THICKNESS)))
bevel = s3d.extrude("TopPlateBevel", s3d.rect(TOP_PLATE_WIDTH, TOP_PLATE_LENGTH), CHAMFER_SIZE, taper=45, on=s3d.Frame((0, 0, BASE_HEIGHT + STEP_HEIGHT + 2 * TOP_PLATE_THICKNESS - CHAMFER_SIZE)))
s3d.join(body, plate, bevel)
slot = s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, SLOT_LENGTH, TOP_PLATE_THICKNESS), y=SLOT_OFFSET)
s3d.cut(body, slot)