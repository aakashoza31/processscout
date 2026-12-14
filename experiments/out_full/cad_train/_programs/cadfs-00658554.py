import sand3d as s3d

LENGTH = 38.1
WIDTH = 25.4
HEIGHT = 12.7
WALL_INSET = 1.5875
POCKET_DEPTH = 1.5875
VERTICAL_CORNER_RADIUS = 0.762
TOP_EDGE_RADIUS = 0.254

body = s3d.extrude("Tray", s3d.rect(LENGTH, WIDTH, r=VERTICAL_CORNER_RADIUS), HEIGHT)
s3d.pocket(body, s3d.rect(LENGTH - 2 * WALL_INSET, WIDTH - 2 * WALL_INSET), depth=POCKET_DEPTH, on=body.face("top"))
s3d.fillet(body, TOP_EDGE_RADIUS, edges="top")