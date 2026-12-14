import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
SHEET_THICKNESS = 5.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 15.0
RIB_SETBACK = 10.0
RIB_SPACING = 20.0
HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 1.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 8.0

base = s3d.extrude("Plate", s3d.poly([
    (-BASE_LENGTH / 2 + CHAMFER_DISTANCE, -BASE_WIDTH / 2),
    (-SLOT_WIDTH / 2, -BASE_WIDTH / 2),
    (-SLOT_WIDTH / 2, -BASE_WIDTH / 2 + SLOT_DEPTH),
    (SLOT_WIDTH / 2, -BASE_WIDTH / 2 + SLOT_DEPTH),
    (SLOT_WIDTH / 2, -BASE_WIDTH / 2),
    (BASE_LENGTH / 2 - CHAMFER_DISTANCE, -BASE_WIDTH / 2),
    (BASE_LENGTH / 2, -BASE_WIDTH / 2 + CHAMFER_DISTANCE),
    (BASE_LENGTH / 2, BASE_WIDTH / 2 - CHAMFER_DISTANCE),
    (BASE_LENGTH / 2 - CHAMFER_DISTANCE, BASE_WIDTH / 2),
    (-BASE_LENGTH / 2 + CHAMFER_DISTANCE, BASE_WIDTH / 2),
    (-BASE_LENGTH / 2, BASE_WIDTH / 2 - CHAMFER_DISTANCE),
    (-BASE_LENGTH / 2, -BASE_WIDTH / 2 + CHAMFER_DISTANCE),
]), SHEET_THICKNESS)
rib_length = BASE_LENGTH - 2 * RIB_SETBACK
rib_profile = s3d.rect(rib_length, RIB_WIDTH, r=FILLET_RADIUS)
ribs = s3d.at(s3d.extrude("Rib", rib_profile, RIB_HEIGHT), on=s3d.grid(1, 2, 0, RIB_SPACING), y=0, z=SHEET_THICKNESS)
# The repeated frame grid is centred, with ribs at the two source offsets.
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, on=[(-BASE_LENGTH / 4, 0), (0, 0), (BASE_LENGTH / 4, 0)])