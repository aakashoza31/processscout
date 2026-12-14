import sand3d as s3d

SPACER_HEIGHT = 30.0
BASE_OUTER_RADIUS = 15.0
TOP_OUTER_RADIUS = 8.0
INNER_RADIUS = 5.0
FLAT_EXTRA = 1.0
CENTRAL_HOLE_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 5.0
CHAMFER_DISTANCE = 0.5

spacer = s3d.revolve("Spacer", [(14.5, 0), (15, 0.5), s3d.spline([(16, 3), (12, 15), (8, 30)]), (5.5, 30), (5, 29.5), (5, 0.5), (5.5, 0)])
spacer = s3d.transform(spacer, rx=-90)