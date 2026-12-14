import sand3d as s3d
OVERALL_LENGTH = 80.0
ARM_WIDTH = 20.0
THICKNESS = 5.0
TAB_SIZE = 15.0
TAB_HEIGHT = 2.0
TAB_HOLE_DIA = 4.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_SPACING = 15.0
CHAMFER_DISTANCE = 1.0

base = s3d.box("cross plate", OVERALL_LENGTH, ARM_WIDTH, THICKNESS)
vertical_arm = s3d.box("vertical arm", ARM_WIDTH, OVERALL_LENGTH, THICKNESS)
s3d.join(base, vertical_arm)
tab = s3d.at(s3d.box("central tab", TAB_SIZE, TAB_SIZE, TAB_HEIGHT), z=THICKNESS)
s3d.join(base, tab)
s3d.hole(base, TAB_HOLE_DIA)
horizontal_slots = s3d.at(s3d.extrude("horizontal slot cutters", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + 1.0), z=1.0, on=s3d.grid(2, 1, SLOT_SPACING).move(x=ARM_WIDTH / 2 + SLOT_SPACING))
s3d.cut(base, horizontal_slots)
vertical_slots = s3d.at(s3d.extrude("vertical slot cutters", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + 1.0), z=1.0, on=s3d.grid(2, 1, SLOT_SPACING).move(y=ARM_WIDTH / 2 + SLOT_SPACING))
s3d.cut(base, vertical_slots)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")