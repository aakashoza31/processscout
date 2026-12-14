import sand3d as s3d

OUTER_RADIUS = 149.02
HOLE_RADIUS = 22.75
THICKNESS = 30.36
HOLE_X = 122.3 - 15.66
HOLE_Y = 24.37 - (-18.18)

part = s3d.cylinder("FilletedExtrusion", 2 * OUTER_RADIUS, THICKNESS)
s3d.fillet(part, THICKNESS / 2, edges="top bottom")
s3d.hole(part, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Y))