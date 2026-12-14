import sand3d as s3d

OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
THICKNESS = 8.0
CAVITY_DIAMETER = 20.0
WALL_THICKNESS = 4.0
HOLE_DIAMETER = 5.5
HOLE_RING_RADIUS = 15.0
HOLE_COUNT = 4
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 5.0
CHAMFER_SIZE = 0.8

part = s3d.box("Part", OUTER_WIDTH, OUTER_HEIGHT, THICKNESS)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS / 2)
rib_left = s3d.at(s3d.copy(rib), x=-OUTER_WIDTH / 2 + RIB_OFFSET + RIB_WIDTH / 2, z=THICKNESS)
rib_right = s3d.at(rib, x=OUTER_WIDTH / 2 - RIB_OFFSET - RIB_WIDTH / 2, z=THICKNESS)
s3d.join(part, rib_left, rib_right)
cavity = s3d.at(s3d.cylinder("cavity", CAVITY_DIAMETER, THICKNESS + 1), z=-0.5)
s3d.cut(part, cavity)
s3d.hole(part, HOLE_DIAMETER, depth=THICKNESS + 1, on=s3d.ring(HOLE_COUNT, HOLE_RING_RADIUS))
s3d.chamfer(part, CHAMFER_SIZE)