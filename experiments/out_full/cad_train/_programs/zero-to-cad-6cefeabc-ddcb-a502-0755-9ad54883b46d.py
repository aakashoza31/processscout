import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 8.0
LOFT_HEIGHT = 30.0
TOP_WIDTH = 30.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_SPACING_X = 25.0
BOLT_SPACING_Y = 15.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 4.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 10.0
SLOT_SPACING = 8.0
SLOT_DEPTH = RIB_THICKNESS * 0.6

RIB_HEIGHT = LOFT_HEIGHT + PLATE_THICKNESS
UPPER_Z = PLATE_THICKNESS + LOFT_HEIGHT + 2
SLOT_COUNT = int(RIB_HEIGHT / SLOT_SPACING)
CUTTER_EXTRA = CHAMFER_SIZE * 2

base = s3d.at(s3d.box("Bracket", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=2)
low_section = s3d.at(s3d.rect(PLATE_LENGTH, PLATE_WIDTH), z=PLATE_THICKNESS + 2)
high_section = s3d.at(s3d.rect(TOP_WIDTH, PLATE_WIDTH * 0.6), z=UPPER_Z)
body = s3d.loft("Loft", low_section, high_section)
s3d.join(base, body)
rib = s3d.box("Rib", RIB_HEIGHT, RIB_THICKNESS, RIB_THICKNESS)
rib = s3d.at(rib, y=PLATE_WIDTH / 2 - RIB_THICKNESS / 2)
other_rib = s3d.transform(s3d.copy(rib), mirror="y")
s3d.join(base, rib, other_rib)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
recess = s3d.box("Pocket cutter", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH + CUTTER_EXTRA)
recess = s3d.at(recess, z=UPPER_Z - POCKET_DEPTH + CUTTER_EXTRA / 2)
s3d.cut(base, recess)
s3d.hole(base, BOLT_HOLE_DIAMETER, on=s3d.grid(2, 2, BOLT_SPACING_X, BOLT_SPACING_Y))
slot = s3d.box("Vent slot", SLOT_WIDTH, SLOT_DEPTH + CUTTER_EXTRA, SLOT_LENGTH)
slot = s3d.at(slot, y=PLATE_WIDTH / 2 - SLOT_DEPTH / 2)
slot = s3d.at(slot, on=s3d.grid(1, SLOT_COUNT, 0, SLOT_SPACING).move(z=2))
s3d.cut(base, slot)