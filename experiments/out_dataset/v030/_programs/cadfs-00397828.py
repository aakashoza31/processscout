import sand3d as s3d

SQUARE_SIDE = 25.0
HOLE_RADIUS = 7.5
EXTRUSION_DEPTH = 100.0

part = s3d.extrude("SquareTube", s3d.rect(SQUARE_SIDE, SQUARE_SIDE), EXTRUSION_DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS)