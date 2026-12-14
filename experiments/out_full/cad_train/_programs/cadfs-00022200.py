import sand3d as s3d

OUTER_WIDTH = 10.0
HOLE_DIAMETER = 8.5
EXTRUSION_DEPTH = 100.0

tube = s3d.extrude("SquareTube", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), EXTRUSION_DEPTH)
s3d.hole(tube, HOLE_DIAMETER)