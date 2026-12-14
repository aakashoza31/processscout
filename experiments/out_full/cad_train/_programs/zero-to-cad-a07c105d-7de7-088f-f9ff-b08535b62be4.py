import sand3d as s3d

SPAN = 100.0
ROOT_THICK = 5.0
TIP_THICK = 2.0
HEIGHT = 12.0
FILLET_RAD = 1.0
CHAMFER_DIST = 0.5
POCKET_WIDTH = 4.0
POCKET_LENGTH = 2.0
POCKET_CENTER_Y = 10.0
POCKET_DEPTH = 2.5

start = s3d.at(s3d.rect(ROOT_THICK, HEIGHT), on=s3d.Frame((0, -SPAN / 2, HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
end = s3d.at(s3d.rect(TIP_THICK, HEIGHT), on=s3d.Frame((0, SPAN / 2, HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
body = s3d.loft("loft_body", start, end)
body = s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=s3d.Frame((0, POCKET_CENTER_Y - SPAN / 2, 0)))
s3d.fillet(body, FILLET_RAD, edges="end")
s3d.chamfer(body, CHAMFER_DIST, edges="start")