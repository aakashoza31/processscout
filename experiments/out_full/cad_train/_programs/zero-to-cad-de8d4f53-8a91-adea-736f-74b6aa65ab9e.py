import sand3d as s3d

OUTER_RADIUS = 30.0
BASE_HEIGHT = 15.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
HOLE_DIAMETER = 5.5
HOLE_CIRCLE_RADIUS = 20.0
CHAMFER_DISTANCE = 1.0

part = s3d.cylinder("Part", OUTER_RADIUS * 2, BASE_HEIGHT)
rib = s3d.at(s3d.cylinder("rib", RIB_WIDTH, RIB_HEIGHT), z=BASE_HEIGHT)
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top", angle=30)
s3d.join(part, rib)
s3d.hole(part, HOLE_DIAMETER, on=s3d.ring(4, HOLE_CIRCLE_RADIUS))