import sand3d as s3d
import math

PLATE_LENGTH = 80
PLATE_WIDTH = 60
PLATE_THICKNESS = 8
SLOT_WIDTH = 16
SLOT_LENGTH = 40
BOSS_RADIUS = 12
BOSS_HEIGHT = 5
BOSS_EMBED = 1
FILLET_RADIUS = 2
HOLE_DIAMETER = 6
COUNTERSINK_DIAMETER = 10
COUNTERSINK_ANGLE = 82
HOLE_PATTERN_RADIUS = 30
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_LENGTH = PLATE_LENGTH - 20

plate = s3d.at(s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=PLATE_THICKNESS / 4)
slot_depth = SLOT_WIDTH + PLATE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT
slot = s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH + SLOT_WIDTH, SLOT_WIDTH), slot_depth), z=PLATE_THICKNESS / 2 + 6 - slot_depth / 2)
s3d.cut(plate, slot)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS + BOSS_HEIGHT / 2 - BOSS_EMBED - 0.5)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS + BOSS_HEIGHT - BOSS_EMBED, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
rib1 = s3d.at(s3d.box("longitudinal rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=0)
rib2 = s3d.at(s3d.box("transverse rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=0)
s3d.join(plate, rib1, rib2)