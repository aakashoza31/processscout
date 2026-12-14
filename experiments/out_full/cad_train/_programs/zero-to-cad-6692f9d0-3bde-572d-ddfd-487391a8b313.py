import sand3d as s3d
ARM_LENGTH = 100
ARM_WIDTH = 30
ARM_THICKNESS = 15
RIB_HEIGHT = 10
RIB_WIDTH = 6
RIB_SPACING = 12
RIB_OFFSET = 15
HOLE_DIAMETER = 8
HOLE_OFFSET = 40
CORNER_FILLET = 2

base = s3d.extrude("base", s3d.rect(ARM_LENGTH, ARM_WIDTH, r=CORNER_FILLET), ARM_THICKNESS)
base = s3d.at(base, z=-ARM_THICKNESS / 2)
ribs = s3d.extrude("rib", s3d.rect(RIB_WIDTH, ARM_WIDTH, r=CORNER_FILLET), RIB_HEIGHT)
ribs = s3d.at(ribs, z=ARM_THICKNESS / 2, on=s3d.grid(5, 1, RIB_SPACING).move(x=-ARM_LENGTH / 2 + RIB_OFFSET + 2 * RIB_SPACING))
base = s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, depth=ARM_THICKNESS + RIB_HEIGHT, on=(-ARM_LENGTH / 2 + HOLE_OFFSET, 0))