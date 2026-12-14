import sand3d as s3d

HALF_WIDTH = 21.05
WIDTH = 2 * HALF_WIDTH
HEIGHT = 23.0
CORNER_RADIUS = 8.0
HOLE_RADIUS_TOP = 13.05
HOLE_RADIUS_BOTTOM = 10.25
CUT_DEPTH = 0.4

body = s3d.extrude("Rounded square body", s3d.rect(WIDTH, WIDTH), HEIGHT)
s3d.fillet(body, CORNER_RADIUS, edges="all")
tapered_hole = s3d.cone("Tapered through-hole tool", 2 * HOLE_RADIUS_BOTTOM, HEIGHT + 2, d2=2 * HOLE_RADIUS_TOP)
s3d.at(tapered_hole, z=-1)
s3d.cut(body, tapered_hole)