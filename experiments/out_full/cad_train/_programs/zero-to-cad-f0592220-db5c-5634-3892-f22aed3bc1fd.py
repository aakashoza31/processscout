import sand3d as s3d
OUTER_DIAMETER = 80.0
HUB_DIAMETER = 30.0
WIDTH = 12.0
SHAFT_BORE_DIAMETER = 12.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 6
FILLET_RADIUS = 1.0
CHAMFER_SIZE = 0.8
KEYSLOT_WIDTH = 4.0
KEYSLOT_DEPTH = 3.0
GROOVE_DEPTH = 2.0
GROOVE_OFFSET = 2.0
TAB_WIDTH = 10.0
TAB_THICKNESS = 4.0
wheel = s3d.at(s3d.cylinder("wheel", OUTER_DIAMETER, WIDTH), y=-3, z=5)
s3d.hole(wheel, SHAFT_BORE_DIAMETER, on=s3d.Frame((0, -3, 5)))
s3d.hole(wheel, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, OUTER_DIAMETER / 2 - (OUTER_DIAMETER / 2 - HUB_DIAMETER / 2) / 2).move(y=-3, z=5))
keyslot = s3d.at(s3d.box("keyslot cutter", KEYSLOT_WIDTH, HUB_DIAMETER, KEYSLOT_DEPTH), y=-3, z=WIDTH - KEYSLOT_DEPTH + 5)
s3d.cut(wheel, keyslot)
groove = s3d.at(s3d.tube("groove cutter", HUB_DIAMETER + 2 * GROOVE_OFFSET, HUB_DIAMETER - 2 * GROOVE_OFFSET, GROOVE_DEPTH), y=-3, z=WIDTH - GROOVE_DEPTH + 5)
s3d.cut(wheel, groove)
s3d.chamfer(wheel, CHAMFER_SIZE, angle=30)
tab = s3d.at(s3d.box("tab", TAB_THICKNESS, WIDTH, TAB_WIDTH), x=TAB_THICKNESS / 2, y=OUTER_DIAMETER / 2 - 3, z=0)
s3d.join(wheel, tab)