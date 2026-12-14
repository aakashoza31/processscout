import sand3d as s3d

WIDTH = 60.0
DEPTH = 40.0
BASE_THICKNESS = 8.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 3.0
CUP_OUTER_RADIUS = 12.0
CUP_WALL_THICKNESS = 2.0
CUP_HEIGHT = 20.0
MOUNTING_HOLE_DIAMETER = 6.0
CHAMFER = 0.8

base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), BASE_THICKNESS)
s3d.hole(base, MOUNTING_HOLE_DIAMETER)
cup_center_y = DEPTH / 2 - CUP_OUTER_RADIUS
cup_outer = s3d.at(s3d.cylinder("cup outer", CUP_OUTER_RADIUS * 2, CUP_HEIGHT), y=cup_center_y, z=BASE_THICKNESS - 0.01)
s3d.join(base, cup_outer)
cup_inner = s3d.at(s3d.cylinder("cup inner", (CUP_OUTER_RADIUS - CUP_WALL_THICKNESS) * 2, CUP_HEIGHT), y=cup_center_y, z=BASE_THICKNESS)
s3d.cut(base, cup_inner)