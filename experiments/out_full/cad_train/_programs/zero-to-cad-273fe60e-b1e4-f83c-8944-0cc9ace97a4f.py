import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
PIVOT_SLOT_LENGTH = 12.0
PIVOT_SLOT_WIDTH = 4.0
RIB_WIDTH = 12.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_COUNT = 3
HOLE_DEPTH = RIB_HEIGHT - 1.0
CHAMFER_DIST = 1.0

base = s3d.box("Base", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.hole(base, PIVOT_SLOT_WIDTH, depth=ARM_THICKNESS, on=(0, 0))
# Replace the circular opening with the capsule slot profile.
s3d.cut(base, s3d.extrude("Slot cutter", s3d.slot(PIVOT_SLOT_LENGTH, PIVOT_SLOT_WIDTH), ARM_THICKNESS))
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=ARM_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(z=ARM_THICKNESS + RIB_HEIGHT))
s3d.chamfer(base, CHAMFER_DIST, angle=30)