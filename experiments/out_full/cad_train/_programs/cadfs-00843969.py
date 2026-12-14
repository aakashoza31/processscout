import sand3d as s3d

OUTER_RADIUS = 4.0
VALLEY_RADIUS = 3.25
RIB_HALF_WIDTH = 0.375
RIB_COUNT = 20
BODY_DEPTH = 38.5
RIB_DEPTH = 40.0
CHAMFER_WIDTH = 0.75

body = s3d.cylinder("ribbed body", 2 * OUTER_RADIUS, RIB_DEPTH)
s3d.chamfer(body, CHAMFER_WIDTH, edges="top bottom")
slot = s3d.box("valley cutter", 2 * (OUTER_RADIUS - VALLEY_RADIUS), RIB_HALF_WIDTH, BODY_DEPTH)
cutters = s3d.at(slot, z=CHAMFER_WIDTH, on=s3d.ring(RIB_COUNT, (OUTER_RADIUS + VALLEY_RADIUS) / 2, start=9))
s3d.cut(body, cutters)