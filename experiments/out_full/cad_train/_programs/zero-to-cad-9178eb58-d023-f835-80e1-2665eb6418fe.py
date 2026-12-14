import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 6.0
RIB_LENGTH = ARM_LENGTH * 0.9
RIB_WIDTH = ARM_WIDTH * 0.6
RIB_THICKNESS = 6.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 5.0
NUM_HOLES = 5
HOLE_EDGE_MARGIN = 5.0
CHAMFER_DIST = 0.5

base = s3d.extrude("Base", s3d.rect(ARM_LENGTH, ARM_WIDTH, chamfer=CHAMFER_DIST), ARM_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, chamfer=CHAMFER_DIST), RIB_THICKNESS), z=ARM_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(NUM_HOLES, 1, (RIB_LENGTH - 2 * HOLE_EDGE_MARGIN) / (NUM_HOLES - 1)))
s3d.chamfer(base, CHAMFER_DIST, edges="bottom")