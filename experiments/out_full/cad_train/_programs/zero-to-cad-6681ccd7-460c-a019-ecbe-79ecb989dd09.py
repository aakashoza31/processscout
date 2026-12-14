import sand3d as s3d

BASE_WIDTH = 80
BASE_HEIGHT = 30
FILLET_RADIUS = 2
KNOB_THICKNESS = 10
CHAMFER_DIST = 0.5
POCKET_DIAMETER = 20
POCKET_DEPTH = 6
SLOT_WIDTH = 3
SLOT_HEIGHT = 12
SLOT_DEPTH = KNOB_THICKNESS - 2

body = s3d.extrude("Knob", s3d.rect(BASE_WIDTH, BASE_HEIGHT, r=FILLET_RADIUS), KNOB_THICKNESS)
body = s3d.at(body, rx=90, y=KNOB_THICKNESS / 2, z=BASE_HEIGHT / 2)
s3d.chamfer(body, CHAMFER_DIST, angle=45)
s3d.hole(body, POCKET_DIAMETER, depth=POCKET_DEPTH, on=s3d.Frame((0, KNOB_THICKNESS / 2, BASE_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
slot = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), SLOT_DEPTH)
slot = s3d.at(slot, x=BASE_WIDTH / 2 - SLOT_DEPTH / 2, y=KNOB_THICKNESS / 2, z=BASE_HEIGHT / 2, rx=90)
s3d.cut(body, slot)