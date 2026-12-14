import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 20.0
WALL_THICKNESS = 1.0
INNER_DRAFT = 0.5
HOLE_DIAMETER = 5.0
NUM_HOLES = 6
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_LENGTH = 8.0
CHAMFER_SIZE = 0.5
NUM_RIBS = 8

spacer = s3d.cylinder("spacer", OUTER_DIAMETER, HEIGHT)
s3d.hole(spacer, HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, OUTER_DIAMETER / 2.0 - WALL_THICKNESS / 2.0))
s3d.chamfer(spacer, CHAMFER_SIZE, edges="top bottom", angle=30)