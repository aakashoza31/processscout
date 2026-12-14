import sand3d as s3d
LENGTH = 100.0
WIDTH = 50.0
HEIGHT = 25.0
TOP_EDGE_RADIUS = 5.0
HOLE_CENTER_X = 20.0
HOLE_CENTER_Y = 20.0
HOLE_RADIUS = 15.0
part = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
s3d.fillet(part, TOP_EDGE_RADIUS, edges="top")
s3d.hole(part, HOLE_RADIUS * 2, on=(HOLE_CENTER_X - LENGTH / 2, HOLE_CENTER_Y - WIDTH / 2))