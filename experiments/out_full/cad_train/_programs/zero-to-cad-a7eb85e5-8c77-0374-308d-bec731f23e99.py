import sand3d as s3d

OUTER_RADIUS = 30
HEIGHT = 50
WALL_THICKNESS = 5
RIB_WIDTH = 2
RIB_HEIGHT = 6
RIB_THICKNESS = 2
RIB_COUNT = 8
HOLE_DIAMETER = 5
HOLE_DEPTH = 15
CHAMFER_SIZE = 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS

body = s3d.cylinder("housing", 2 * OUTER_RADIUS, HEIGHT - CHAMFER_SIZE)
top = s3d.at(s3d.cone("top taper", 2 * OUTER_RADIUS, CHAMFER_SIZE, d2=2 * (OUTER_RADIUS - CHAMFER_SIZE)), z=HEIGHT - CHAMFER_SIZE)
s3d.join(body, top)
cavity = s3d.cylinder("interior cavity", 2 * INNER_RADIUS, HEIGHT - WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_RADIUS - RIB_THICKNESS / 2), z=(HEIGHT - RIB_HEIGHT) / 2)
s3d.join(body, ribs)