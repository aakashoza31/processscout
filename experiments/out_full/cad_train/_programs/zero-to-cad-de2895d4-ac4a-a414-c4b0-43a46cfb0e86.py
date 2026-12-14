import sand3d as s3d

OUTER = 80
INNER = 60
BASE = 8
TAB_W = 7
TAB_H = 36
TAB_DEPTH = 3
HOLE_D = 4
HOLE_DEPTH = 7

body = s3d.extrude("tray", s3d.rect(OUTER, OUTER, chamfer=2), BASE)
s3d.pocket(body, s3d.rect(INNER, INNER, r=5), depth=5, on=body.face("top"))
tabs = s3d.extrude("tabs", s3d.rect(TAB_W, TAB_DEPTH), TAB_H)
tabs = s3d.at(tabs, on=s3d.grid(3, 1, 13).move(y=OUTER / 2 - 1), z=-14)
s3d.join(body, tabs)
s3d.hole(body, HOLE_D, depth=HOLE_DEPTH, on=(-24, 24))
s3d.transform(body, rz=90)
