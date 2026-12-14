import sand3d as s3d

COLLAR_LENGTH = 30.0
OUTER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_DEPTH = 8.0
RIB_COUNT = 6
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
CHAMFER_DISTANCE = 0.5

collar = s3d.tube("Collar", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, COLLAR_LENGTH)
screw_tool = s3d.at(s3d.cylinder("Set screw clearance", SET_SCREW_DIAMETER, SET_SCREW_DEPTH), x=OUTER_DIAMETER / 2 - SET_SCREW_DEPTH / 2, z=COLLAR_LENGTH / 2, ry=90)
s3d.cut(collar, screw_tool)
s3d.chamfer(collar, CHAMFER_DISTANCE, angle=30)
rib = s3d.extrude("Internal rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), COLLAR_LENGTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - WALL_THICKNESS + RIB_HEIGHT / 2))
s3d.join(collar, ribs)