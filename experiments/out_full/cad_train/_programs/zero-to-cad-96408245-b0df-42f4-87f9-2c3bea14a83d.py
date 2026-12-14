import sand3d as s3d

OVERALL_HEIGHT = 80.0
STEP_HEIGHT = 10.0
BASE_WIDTH = 30.0
TOP_WIDTH = 10.0
THICKNESS = 5.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 30.0
FILLET_RADIUS = 2.0
ARRAY_COUNT = 5
ARRAY_SPACING = 40.0
BASE_PLATE_THICKNESS_Z = 5.0
PLATE_WIDTH = ARRAY_SPACING * (ARRAY_COUNT - 1) + 2 * BASE_WIDTH

plate = s3d.box("Assembly", PLATE_WIDTH, THICKNESS, BASE_PLATE_THICKNESS_Z)
fin = s3d.loft("Fin", s3d.at(s3d.rect(BASE_WIDTH, THICKNESS), z=0), s3d.at(s3d.rect(27.5, THICKNESS), z=STEP_HEIGHT), s3d.at(s3d.rect(25, THICKNESS), z=2 * STEP_HEIGHT), s3d.at(s3d.rect(22.5, THICKNESS), z=3 * STEP_HEIGHT), s3d.at(s3d.rect(20, THICKNESS), z=4 * STEP_HEIGHT), s3d.at(s3d.rect(17.5, THICKNESS), z=5 * STEP_HEIGHT), s3d.at(s3d.rect(15, THICKNESS), z=6 * STEP_HEIGHT), s3d.at(s3d.rect(12.5, THICKNESS), z=7 * STEP_HEIGHT), s3d.at(s3d.rect(TOP_WIDTH, THICKNESS), z=OVERALL_HEIGHT))
s3d.fillet(fin, FILLET_RADIUS, edges="end")
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, THICKNESS + 0.1, SLOT_HEIGHT), z=OVERALL_HEIGHT / 2 - SLOT_HEIGHT / 2)
s3d.cut(fin, slot)
fins = s3d.at(fin, on=s3d.grid(ARRAY_COUNT, 1, ARRAY_SPACING))
s3d.join(plate, fins)