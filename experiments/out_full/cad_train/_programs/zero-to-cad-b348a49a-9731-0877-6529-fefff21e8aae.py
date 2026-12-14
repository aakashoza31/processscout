import sand3d as s3d
OUTER_RADIUS = 30.0
KNOB_HEIGHT = 40.0
BASE_THICKNESS = 6.0
WALL_THICKNESS = 4.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
SHAFT_RADIUS = 5.0
RIB_WIDTH = 4.0
RIB_DEPTH = 8.0
RIB_HEIGHT = 12.0
RIB_COUNT = 6
CHAMFER_DISTANCE = 1.0

body = s3d.extrude("Knob", s3d.circle(2 * OUTER_RADIUS), KNOB_HEIGHT)
interior = s3d.at(s3d.cylinder("Interior cutter", 2 * INNER_RADIUS, KNOB_HEIGHT - BASE_THICKNESS), z=BASE_THICKNESS)
s3d.cut(body, interior)
s3d.hole(body, 2 * SHAFT_RADIUS)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, OUTER_RADIUS - RIB_DEPTH / 2), z=BASE_THICKNESS)
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")