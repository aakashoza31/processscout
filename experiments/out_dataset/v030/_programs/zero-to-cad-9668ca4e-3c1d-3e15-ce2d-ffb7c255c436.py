import sand3d as s3d

FLANGE_RADIUS = 40.0
FLANGE_THICKNESS = 8.0
TAB_LENGTH = 30.0
TAB_WIDTH = 20.0
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 30.0
FILLET_RADIUS = 2.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 4.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 5.0
POCKET_DEPTH = 3.0

flange = s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS)
tab = s3d.extrude("tab", s3d.rect(TAB_LENGTH, TAB_WIDTH, r=FILLET_RADIUS), FLANGE_THICKNESS)
tab = s3d.at(tab, x=FLANGE_RADIUS + TAB_LENGTH / 2, z=-FLANGE_THICKNESS / 2)
s3d.join(flange, tab)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(flange, boss)
s3d.hole(flange, HOLE_DIAMETER, depth=FLANGE_THICKNESS + TAB_LENGTH + BOSS_HEIGHT, on=s3d.ring(8, HOLE_PATTERN_RADIUS).move(z=FLANGE_THICKNESS + BOSS_HEIGHT))
pocket = s3d.at(s3d.extrude("pocket_tool", s3d.rect(TAB_WIDTH - 4, TAB_LENGTH / 2), POCKET_DEPTH), x=FLANGE_RADIUS + TAB_LENGTH / 4, z=-FLANGE_THICKNESS / 2)
s3d.cut(flange, pocket)
