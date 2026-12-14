import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 6.0
RIB_HEIGHT = 10.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 4.0
RIB_SPACING = 20.0
RIB_COUNT = 3
HOLE_DIAMETER = 2.0
HOLE_DEPTH = 5.0
CHAMFER_SIZE = 0.5

bracket = s3d.extrude("Bracket", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(bracket, ribs)
s3d.chamfer(bracket, CHAMFER_SIZE, edges="side", angle=30)