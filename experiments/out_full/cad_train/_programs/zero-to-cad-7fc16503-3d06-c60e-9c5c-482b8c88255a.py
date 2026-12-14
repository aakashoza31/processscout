import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 15.0
ARM_THICKNESS = 10.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 2.0
RIB_SPACING = 8.0
PIN_HOLE_DIAMETER = 4.0
PIN_HOLE_OFFSET = 20.0
CHAMFER_SIZE = 0.5
ETCH_DEPTH = 0.2
base = s3d.extrude("Base", s3d.rect(ARM_LENGTH, ARM_WIDTH), ARM_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT), on=s3d.grid(10, 1, RIB_SPACING).move(x=-3), z=ARM_THICKNESS)
s3d.join(base, ribs)
s3d.hole(base, PIN_HOLE_DIAMETER, on=(-ARM_LENGTH / 2 + PIN_HOLE_OFFSET, 0))
s3d.pocket(base, s3d.rect(ARM_LENGTH - 10, ETCH_DEPTH), depth=ETCH_DEPTH, on=base.face("top").move(y=ARM_THICKNESS / 2))