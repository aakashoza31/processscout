import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 20.0
BASE_DEPTH = 10.0
LINE_WIDTH = 0.4
CIRCLE_RADIUS = 12.0
CIRCLE_HEIGHT = 5.0
KEY_WIDTH = 4.0
KEY_DEPTH = 3.0
CHAMFER_DISTANCE = 0.8
FILLET_RADIUS = 2.0
TAB_WIDTH = 30.0
TAB_THICKNESS = 4.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 15.0

part = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_HEIGHT, r=FILLET_RADIUS), BASE_DEPTH)
boss = s3d.at(s3d.cylinder("raised circle", CIRCLE_RADIUS * 2, CIRCLE_HEIGHT), z=BASE_DEPTH)
s3d.join(part, boss)
s3d.pocket(part, s3d.rect(KEY_WIDTH, KEY_DEPTH), depth=CIRCLE_HEIGHT / 2 + 0.01, on=part.face("top"))
tab = s3d.at(s3d.box("tab", TAB_WIDTH, BASE_DEPTH + 0.01, TAB_THICKNESS), y=BASE_HEIGHT / 2 + BASE_DEPTH / 2 - 0.005, z=BASE_DEPTH)
s3d.join(part, tab)
hole_frames = [s3d.Frame((-HOLE_SPACING / 2, BASE_HEIGHT, BASE_DEPTH + TAB_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((HOLE_SPACING / 2, BASE_HEIGHT, BASE_DEPTH + TAB_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))]
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)