import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
BOSS_LENGTH = 30.0
BOSS_WIDTH = 20.0
BOSS_HEIGHT = 10.0
BOSS_FILLET_RADIUS = 2.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 8.0

rib_outer_length = BOSS_LENGTH + 2 * RIB_THICKNESS
rib_outer_width = BOSS_WIDTH + 2 * RIB_THICKNESS

plate = s3d.box("result", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib = s3d.at(s3d.box("rib", rib_outer_length, rib_outer_width, RIB_HEIGHT), z=PLATE_THICKNESS)
boss = s3d.at(s3d.box("boss", BOSS_LENGTH, BOSS_WIDTH, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.fillet(boss, BOSS_FILLET_RADIUS, edges="top")
s3d.join(plate, rib, boss)
s3d.hole(plate, HOLE_DIAMETER, on=[(HOLE_OFFSET, HOLE_OFFSET)])