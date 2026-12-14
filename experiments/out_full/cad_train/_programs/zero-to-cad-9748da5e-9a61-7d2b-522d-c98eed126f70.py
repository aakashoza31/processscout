import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 20
ARM_THICKNESS = 10
PIVOT_RADIUS = 6
PIVOT_OFFSET = 20
RIB_THICKNESS = 2
RIB_SPACING = 6
RIB_HEIGHT = ARM_THICKNESS - 4
BLIND_HOLE_DIAMETER = 5
BLIND_HOLE_DEPTH = 8
CHAMFER_SIZE = 0.5

base = s3d.box("result", ARM_WIDTH, ARM_LENGTH, ARM_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, angle=45)
s3d.hole(base, PIVOT_RADIUS * 2, on=(0, ARM_LENGTH / 2 - PIVOT_OFFSET))
pocket_length = ARM_LENGTH - 2 * PIVOT_OFFSET
for x_center in (-6, 2):
    pocket = s3d.at(s3d.box("rib_pocket", RIB_THICKNESS, pocket_length, RIB_HEIGHT), x=x_center, z=2)
    s3d.cut(base, pocket)
s3d.hole(base, BLIND_HOLE_DIAMETER, on=base.face("bottom").move(y=-ARM_LENGTH / 2 + BLIND_HOLE_DEPTH / 2), depth=BLIND_HOLE_DEPTH)
