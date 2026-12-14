import sand3d as s3d

OUTER_RADIUS = 30.0
FLANGE_THICKNESS = 5.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 6
HOLE_PITCH_RADIUS = 20.0
FILLET_RADIUS = 1.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 1.0
RIB_OFFSET = BOSS_RADIUS + 2.0
TAB_WIDTH = 5.0
TAB_LENGTH = 12.0
TAB_THICKNESS = 2.0
CUTTER_DEPTH = FLANGE_THICKNESS * 2

flange = s3d.cylinder("flange", OUTER_RADIUS * 2, FLANGE_THICKNESS)
s3d.hole(flange, BOSS_RADIUS * 2)
s3d.hole(flange, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PITCH_RADIUS))
s3d.fillet(flange, FILLET_RADIUS, edges="all")
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(flange, s3d.at(boss, z=0))
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, BOSS_HEIGHT + FLANGE_THICKNESS)
s3d.join(flange, s3d.at(rib, x=RIB_OFFSET))
tab = s3d.box("tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS)
tabs = s3d.at(tab, on=s3d.ring(4, OUTER_RADIUS))
s3d.join(flange, tabs)