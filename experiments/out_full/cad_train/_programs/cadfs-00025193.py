import sand3d as s3d

CUBE_SIDE = 40.0
EXTRUDE_DEPTH = 40.0
TOP_HOLE_RADIUS = 15.91
FRONT_HOLE_RADIUS = 16.55
RIGHT_HOLE_RADIUS = 16.64
FRONT_SKETCH_OFFSET = 21.73
RIGHT_SKETCH_OFFSET = 21.75

body = s3d.box("Body", CUBE_SIDE, CUBE_SIDE, CUBE_SIDE)
s3d.hole(body, TOP_HOLE_RADIUS * 2, on=body.face("top"))
s3d.hole(body, FRONT_HOLE_RADIUS * 2, on=s3d.Frame((0, -CUBE_SIDE / 2, CUBE_SIDE - FRONT_SKETCH_OFFSET), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(body, RIGHT_HOLE_RADIUS * 2, on=s3d.Frame((CUBE_SIDE / 2, -CUBE_SIDE + RIGHT_SKETCH_OFFSET, CUBE_SIDE / 2), normal=(1, 0, 0), up=(0, 0, 1)))