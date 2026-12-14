import sand3d as s3d

BASE_DIAMETER = 80.0
BASE_THICKNESS = 8.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 10.0
TAB_OVERLAP = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0
HOLE_DIAMETER = 6.0
TAP_DEPTH = 5.0
HOLE_PATTERN_RADIUS = 30.0
CHAMFER_SIZE = 0.8
VENT_WIDTH = 2.0
VENT_LENGTH = 12.0
VENT_DEPTH = 2.0
VENT_OFFSET = 5.0

base = s3d.cylinder("base", BASE_DIAMETER, BASE_THICKNESS)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, BASE_THICKNESS), x=BASE_DIAMETER / 2 + TAB_WIDTH / 2 - TAB_OVERLAP)
s3d.join(base, tab)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, depth=TAP_DEPTH, on=s3d.ring(6, HOLE_PATTERN_RADIUS).move(z=BASE_THICKNESS + BOSS_HEIGHT))
vent = s3d.at(s3d.box("vent", VENT_LENGTH, VENT_WIDTH, VENT_DEPTH), z=BASE_THICKNESS - VENT_DEPTH)
vents = s3d.at(vent, on=s3d.ring(12, BASE_DIAMETER / 2 - VENT_OFFSET, start=15))
s3d.cut(base, vents)
s3d.chamfer(base, CHAMFER_SIZE, angle=1)
