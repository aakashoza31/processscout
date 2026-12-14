import sand3d as s3d
import math
OUTER_RADIUS = 40.0
BASE_RADIUS = 30.0
TOOTH_DEPTH = 5.0
TOOTH_COUNT = 30
THICKNESS = 10.0
HUB_RADIUS = BASE_RADIUS - TOOTH_DEPTH / 2
HUB_HEIGHT = THICKNESS
LUB_HOLE_DIAM = 2.0
LUB_HOLE_COUNT = 12
CHAMFER_DIM = 1.0
POCKET_W = 12.0
POCKET_H = 6.0
POCKET_DEPTH = 2.0
TAB_W = 8.0
TAB_H = 3.0
TAB_THICK = 2.0
TOOTH_WIDTH = 2 * math.pi * BASE_RADIUS / TOOTH_COUNT * 0.6
body = s3d.cylinder("Gear body", 2 * OUTER_RADIUS, THICKNESS)
s3d.pocket(body, s3d.rect(POCKET_W, POCKET_H), depth=POCKET_DEPTH, on=body.face("top"))
s3d.hole(body, LUB_HOLE_DIAM, on=s3d.ring(LUB_HOLE_COUNT, BASE_RADIUS - TOOTH_DEPTH / 2))
tab = s3d.box("Mounting tab", TAB_W, TAB_H, TAB_THICK)
tab = s3d.chamfer(tab, CHAMFER_DIM, edges="top")
tab = s3d.at(tab, z=THICKNESS)
s3d.join(body, tab)