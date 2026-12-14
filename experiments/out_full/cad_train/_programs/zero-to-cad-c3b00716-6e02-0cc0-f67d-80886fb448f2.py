import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
HOLE_DIAMETER = 2
HOLE_DEPTH = 5

result = s3d.box("result", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.hole(result, HOLE_DIAMETER, depth=HOLE_DEPTH, on=result.face("top"))