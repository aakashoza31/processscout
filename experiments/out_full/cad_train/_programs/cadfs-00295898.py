import sand3d as s3d
WIDTH = 101.6
HEIGHT = 76.2
DEPTH = 101.6
EDGE_CHAMFER = 25.4
HOLE_HALF_DIAGONAL = 2.25
HOLE_CENTER_Y = 25.4
HOLE_CHAMFER = 1.5875
CUTTER_EXTENSION = 152.4
body = s3d.box("Body", WIDTH, HEIGHT, DEPTH)
s3d.chamfer(body, EDGE_CHAMFER)
diamond = s3d.poly([(-HOLE_HALF_DIAGONAL, HOLE_CENTER_Y), (0, HOLE_CENTER_Y - HOLE_HALF_DIAGONAL), (HOLE_HALF_DIAGONAL, HOLE_CENTER_Y), (0, HOLE_CENTER_Y + HOLE_HALF_DIAGONAL)])
cutter = s3d.at(s3d.extrude("Diamond cutter", diamond, CUTTER_EXTENSION), z=(DEPTH - CUTTER_EXTENSION) / 2)
body = s3d.cut(body, cutter)
body = s3d.chamfer(body, HOLE_CHAMFER, edges="cut")