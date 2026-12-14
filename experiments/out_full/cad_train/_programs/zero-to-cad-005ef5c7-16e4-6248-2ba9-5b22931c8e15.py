import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 30.0
CHAMFER_SIZE = 1.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_SPACING = 30.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
RIB_EDGE_OFFSET = 2.0

base = s3d.box("Parametric arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE)
s3d.hole(base, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING).move(y=ARM_THICKNESS / 2))
rib_count = int((ARM_LENGTH - RIB_SPACING) // RIB_SPACING) + 1
ribs = [s3d.at(s3d.box("rib", RIB_THICKNESS, ARM_WIDTH - 2 * RIB_EDGE_OFFSET, RIB_HEIGHT), x=-ARM_LENGTH / 2 + RIB_SPACING / 2 + i * RIB_SPACING, z=ARM_THICKNESS) for i in range(rib_count)]
s3d.join(base, ribs)
slot_tool = s3d.box("side slot", SLOT_HEIGHT, SLOT_WIDTH + CHAMFER_SIZE / 100, SLOT_WIDTH)
slots = [s3d.at(s3d.copy(slot_tool), y=side * (ARM_WIDTH / 2 - SLOT_WIDTH / 2 + CHAMFER_SIZE / 200), z=(ARM_THICKNESS - SLOT_WIDTH) / 2) for side in (-1, 1)]
s3d.delete(slot_tool)
s3d.cut(base, slots)
