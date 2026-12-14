import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 14.0
SLOT_OFFSET = 5.0
RIB_WIDTH = 20.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 4.0
POCKET_DIA = 12.0
POCKET_DEPTH = 6.0
TAP_CLEARANCE = 10.0
CHAMFER_SIZE = 1.0
SLOT_DEPTH = ARM_THICKNESS + 2
CUTTER_EXTRA = ARM_THICKNESS
CUTTER_HEIGHT = ARM_THICKNESS + CUTTER_EXTRA * 2
HOLE_EXTRA = ARM_THICKNESS

arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
# Side slots break through the long sides; their height exceeds the arm thickness.
slots = s3d.extrude("Side slots", s3d.rect(SLOT_WIDTH, SLOT_DEPTH), SLOT_HEIGHT, both=True)
slots = s3d.at(slots, y=ARM_WIDTH / 2 - SLOT_DEPTH / 2, z=ARM_THICKNESS / 2)
slots_mirror = s3d.transform(s3d.copy(slots), mirror="y")
s3d.cut(arm, slots, slots_mirror)
# Counterbore and clearance hole share a centre, one quarter of the length left of centre.
hole_x = -ARM_LENGTH / 4
s3d.hole(arm, TAP_CLEARANCE, on=(hole_x, 0), depth=ARM_THICKNESS)
s3d.hole(arm, POCKET_DIA, on=(hole_x, 0), depth=POCKET_DEPTH, cbore=(POCKET_DIA, POCKET_DEPTH))