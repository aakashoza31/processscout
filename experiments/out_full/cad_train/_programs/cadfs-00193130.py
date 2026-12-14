import sand3d as s3d
import math

HALF_WIDTH = 0.5
THICKNESS = 1.0
EXTRUSION_DEPTH = 1.0
RADIUS_0 = math.sqrt(6.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_1 = math.sqrt(12.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_2 = math.sqrt(30.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_3 = math.sqrt(42.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_4 = math.sqrt(72.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_5 = math.sqrt(90.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_6 = math.sqrt(132.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_7 = math.sqrt(156.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_8 = math.sqrt(210.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_9 = math.sqrt(240.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_10 = math.sqrt(306.0 + HALF_WIDTH * HALF_WIDTH)
RADIUS_11 = math.sqrt(342.0 + HALF_WIDTH * HALF_WIDTH)

solid = s3d.cylinder("central_region", 2 * RADIUS_0, EXTRUSION_DEPTH)
for outer_d, inner_d in ((2 * RADIUS_1, 2 * RADIUS_0), (2 * RADIUS_3, 2 * RADIUS_2), (2 * RADIUS_5, 2 * RADIUS_4), (2 * RADIUS_7, 2 * RADIUS_6), (2 * RADIUS_9, 2 * RADIUS_8), (2 * RADIUS_11, 2 * RADIUS_10)):
    ring_outer = s3d.cylinder("ring_outer", outer_d, EXTRUSION_DEPTH)
    ring_inner = s3d.cylinder("ring_inner", inner_d, EXTRUSION_DEPTH)
    s3d.cut(ring_outer, ring_inner)
    s3d.join(solid, ring_outer)

spoke_length = 2 * RADIUS_11
horizontal_spoke = s3d.box("horizontal_connector", spoke_length, 2 * HALF_WIDTH, EXTRUSION_DEPTH)
vertical_spoke = s3d.box("vertical_connector", 2 * HALF_WIDTH, spoke_length, EXTRUSION_DEPTH)
s3d.join(solid, horizontal_spoke, vertical_spoke)
