import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 20
ARM_THICKNESS = 8
PIVOT_HOLE_DIA = 5
DOWEL_HOLE_DIA = 4
SLOT_WIDTH = 3
SLOT_LENGTH = 12
SLOT_COUNT = 4
SLOT_MARGIN = 12
ETCH_WIDTH = 10
ETCH_HEIGHT = 6
ETCH_DEPTH = 0.5
CHAMFER_SIZE = 0.5
RIB_WIDTH = 15
RIB_LENGTH = 8
RIB_THICK = 2
RIB_NOTCH_DIA = 4

arm = s3d.extrude("arm", s3d.poly([(-ARM_LENGTH / 2, -ARM_THICKNESS / 2 + CHAMFER_SIZE), (-ARM_LENGTH / 2 + CHAMFER_SIZE, -ARM_THICKNESS / 2), (ARM_LENGTH / 2 - CHAMFER_SIZE, -ARM_THICKNESS / 2), (ARM_LENGTH / 2, -ARM_THICKNESS / 2 + CHAMFER_SIZE), (ARM_LENGTH / 2, ARM_THICKNESS / 2 - CHAMFER_SIZE), (ARM_LENGTH / 2 - CHAMFER_SIZE, ARM_THICKNESS / 2), (-ARM_LENGTH / 2 + CHAMFER_SIZE, ARM_THICKNESS / 2), (-ARM_LENGTH / 2, ARM_THICKNESS / 2 - CHAMFER_SIZE)]), ARM_WIDTH)
arm = s3d.transform(arm, rx=90, y=ARM_WIDTH / 2, z=ARM_THICKNESS / 2 + RIB_THICK)
# The bore is at the source pivot offset, midway between the two central slots.
s3d.hole(arm, PIVOT_HOLE_DIA, on=(-ARM_LENGTH / 2 + ARM_LENGTH * 0.3, 0))
slot_spacing = (ARM_LENGTH - 2 * SLOT_MARGIN) / (SLOT_COUNT - 1)
slots = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, ARM_THICKNESS + ARM_THICKNESS), on=s3d.grid(SLOT_COUNT, 1, slot_spacing))
s3d.cut(arm, slots)
etch = s3d.at(s3d.box("etch", ETCH_DEPTH + ARM_THICKNESS / 2, ETCH_WIDTH, ETCH_HEIGHT), x=ARM_LENGTH / 2 - ETCH_DEPTH / 2, z=ARM_THICKNESS / 2 + RIB_THICK)
s3d.cut(arm, etch)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_THICK), z=0)
s3d.join(arm, rib)
notch = s3d.at(s3d.cylinder("rib notch", RIB_NOTCH_DIA, RIB_LENGTH / 2 + ARM_THICKNESS), x=RIB_WIDTH / 2 - RIB_NOTCH_DIA / 2, y=RIB_LENGTH / 2 - (RIB_LENGTH / 2 + ARM_THICKNESS) / 2, z=RIB_THICK / 2, rx=90)
s3d.cut(arm, notch)