import sand3d as s3d

HALF_LENGTH = 49
HALF_WIDTH = 9.5
CORNER_RADIUS = 5
EXTRUSION_DEPTH = 30
EDGE_FILLET_RADIUS = 3

bar = s3d.extrude("Rounded bar", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH, r=CORNER_RADIUS), EXTRUSION_DEPTH)
s3d.fillet(bar, EDGE_FILLET_RADIUS, edges="top bottom")