import sand3d as s3d
COVER_DIAMETER = 80.0
COVER_THICKNESS = 8.0
FILLET_RADIUS = 2.0
TAB_WIDTH = 6.0
TAB_LENGTH = 20.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0
VENT_SQUARE_SIZE = 6.0
VENT_CIRCLE_RADIUS = 25.0
VENT_COUNT = 12
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 3.0
CHAMFER_DISTANCE = 0.5
base = s3d.cylinder("cover", COVER_DIAMETER, COVER_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="top bottom")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=COVER_THICKNESS)
s3d.join(base, boss)
tab = s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_LENGTH, chamfer=CHAMFER_DISTANCE), COVER_THICKNESS)
tab = s3d.at(tab, x=COVER_DIAMETER / 2 - TAB_WIDTH / 2)
tab_left = s3d.transform(s3d.copy(tab), mirror="x")
tab_top = s3d.transform(s3d.copy(tab), rz=90)
tab_bottom = s3d.transform(s3d.copy(tab), rz=270)
s3d.join(base, tab, tab_left, tab_top, tab_bottom)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
vent = s3d.extrude("vent", s3d.rect(VENT_SQUARE_SIZE, VENT_SQUARE_SIZE), COVER_THICKNESS)
vent = s3d.at(vent, z=COVER_THICKNESS - BOSS_HEIGHT)
s3d.cut(base, s3d.at(vent, on=s3d.ring(VENT_COUNT, VENT_CIRCLE_RADIUS)))