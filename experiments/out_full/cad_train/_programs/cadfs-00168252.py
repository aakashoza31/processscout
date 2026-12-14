import sand3d as s3d

BLOCK_WIDTH = 57.59
BLOCK_DEPTH = 54.27
BLOCK_HEIGHT = 25.4
HOLE_DIAMETER = 11.0
HOLE_DEPTH = 6.35

body = s3d.box("RectangularBlock", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=body.face("top"))