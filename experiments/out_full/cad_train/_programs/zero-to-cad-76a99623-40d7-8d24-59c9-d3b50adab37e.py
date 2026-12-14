import sand3d as s3d

HUB_RADIUS = 12
HUB_HEIGHT = 6
OUTER_RADIUS = 45
RIB_WIDTH = 3
RIB_COUNT = 8
FILLET_RADIUS = 2
CHAMFER_DIST = 0.5

result = s3d.cylinder("combined", 2 * OUTER_RADIUS, HUB_HEIGHT)
s3d.chamfer(result, CHAMFER_DIST, angle=30)
