import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 30.0
THICKNESS = 8.0
TAB_LENGTH = 30.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 5.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 4.0
FILLET_RADIUS = 1.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 2.0
RIB_SPACING = 12.0
RIB_COUNT = 2

base = s3d.extrude("Bracket", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), THICKNESS)
tab = s3d.at(s3d.extrude("Tab", s3d.rect(TAB_LENGTH, TAB_WIDTH, r=FILLET_RADIUS), TAB_HEIGHT), x=(BASE_LENGTH - TAB_LENGTH) / 2, z=THICKNESS)
s3d.join(base, tab)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, r=FILLET_RADIUS), THICKNESS)
ribs = s3d.at(rib, x=-BASE_LENGTH / 2 + RIB_SPACING, y=-BASE_WIDTH / 2 + RIB_SPACING, z=THICKNESS)
rib_two = s3d.at(s3d.copy(ribs), y=RIB_SPACING)
s3d.join(base, ribs, rib_two)