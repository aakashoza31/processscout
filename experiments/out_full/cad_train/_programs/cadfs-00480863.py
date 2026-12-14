import sand3d as s3d

HALF_WIDTH = 66.74
HALF_HEIGHT = 21.0
EXTRUSION_DEPTH = 2.286

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), EXTRUSION_DEPTH)
