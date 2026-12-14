import sand3d as s3d

WIDTH = 40.0
DEPTH = 30.0
BASE_THICKNESS = 8.0
RIB_WIDTH = 10.0
RIB_SETBACK = 5.0
RIB_HEIGHT = 2.0
HOLE_DIAMETER = 8.0
CHAMFER_DISTANCE = 1.0

base = s3d.box("Spacer", WIDTH, DEPTH, BASE_THICKNESS)
rib_length = DEPTH - 2 * RIB_SETBACK
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top")
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER)
