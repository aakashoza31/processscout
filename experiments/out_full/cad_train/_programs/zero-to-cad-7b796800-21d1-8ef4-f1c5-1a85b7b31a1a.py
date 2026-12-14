import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 10.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 60.0
SLOT_OFFSET = 20.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 15.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 30.0
HOLE_DEPTH = BASE_THICKNESS + BOSS_HEIGHT - 2.0
CHAMFER_ANGLE_DEG = 30.0
CHAMFER_LENGTH = BASE_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=CHAMFER_LENGTH), BASE_THICKNESS)
s3d.cut(base,
    s3d.at(s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BASE_THICKNESS), x=-SLOT_OFFSET),
    s3d.at(s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BASE_THICKNESS), x=SLOT_OFFSET))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=0)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 2, BASE_WIDTH - 2 * RIB_SPACING, BASE_LENGTH - 2 * RIB_SPACING))
s3d.join(base, ribs)