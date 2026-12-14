import sand3d as s3d
import math

FLANGE_RADIUS = 35.0
FLANGE_THICKNESS = 8.0
TAB_LENGTH = 20.0
TAB_WIDTH = 15.0
TAB_FILLET_RADIUS = 0.8
HOLE_DIAMETER = 4.0
HOLE_PATTERN_RADIUS = 30.0
BOSS_DIAMETER = 6.0
BOSS_HEIGHT = 4.0
RIB_WIDTH = 5.0
RIB_DEPTH = 4.0
RIB_HEIGHT = 10.0

part = s3d.cylinder("Part", 2 * FLANGE_RADIUS, FLANGE_THICKNESS)
tab_center_x = FLANGE_RADIUS + TAB_LENGTH / 4.0
rib_center_x = FLANGE_RADIUS + RIB_DEPTH / 2.0 - 0.5
tab = s3d.at(s3d.box("Tab", TAB_LENGTH, TAB_WIDTH, FLANGE_THICKNESS), x=tab_center_x)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, FLANGE_THICKNESS), x=rib_center_x)
s3d.join(part, tab, rib)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=tab_center_x, z=FLANGE_THICKNESS)
s3d.join(part, boss)
holes = s3d.ring(6, HOLE_PATTERN_RADIUS, start=0, angle=60)
s3d.hole(part, HOLE_DIAMETER, on=holes)