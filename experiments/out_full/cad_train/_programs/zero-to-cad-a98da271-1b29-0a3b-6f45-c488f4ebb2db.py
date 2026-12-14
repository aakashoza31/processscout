import sand3d as s3d
ARM_LENGTH = 70
ARM_THICKNESS = 10
ARM_WIDTH = 8
FLANGE_RADIUS = 12
HOLE_DIAMETER = 5
RIB_WIDTH = 6
RIB_HEIGHT = 4
SLOT_WIDTH = 4
CHAMFER_DIST = 1
base_height = ARM_THICKNESS + 2 * FLANGE_RADIUS
base = s3d.extrude("base", s3d.poly([(0, 0), (ARM_LENGTH, 0), (ARM_LENGTH, ARM_THICKNESS), s3d.arc(center=(ARM_LENGTH, ARM_THICKNESS + FLANGE_RADIUS), r=FLANGE_RADIUS, start=-90, end=90), (0, base_height)]), ARM_WIDTH)
s3d.hole(base, HOLE_DIAMETER, on=(ARM_LENGTH, ARM_THICKNESS + FLANGE_RADIUS))
rib_cutter = s3d.at(s3d.box("rib cutter", RIB_WIDTH, RIB_HEIGHT, ARM_WIDTH + 2 * ARM_WIDTH), x=ARM_LENGTH / 2, y=0, z=-ARM_WIDTH)
s3d.cut(base, rib_cutter)
slot_cutter = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, ARM_WIDTH, ARM_WIDTH + 2 * ARM_WIDTH), x=ARM_LENGTH / 4, y=0, z=-ARM_WIDTH)
s3d.cut(base, slot_cutter)
s3d.chamfer(base, CHAMFER_DIST)