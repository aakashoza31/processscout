import sand3d as s3d
import math

PLATE_LEG_LENGTH = 80.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 4.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0

base_a = s3d.at(s3d.box("Base leg A", PLATE_LEG_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), x=-1.25)
base_b = s3d.at(s3d.box("Base leg B", PLATE_WIDTH, PLATE_LEG_LENGTH, PLATE_THICKNESS), x=-1.25, y=-1.25)
base = s3d.join(base_a, base_b)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=13.75, y=13.75)
combined = s3d.join(base, boss)
rib1 = s3d.at(s3d.box("Rib 1", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), x=38.75, y=13.75)
rib2 = s3d.at(s3d.box("Rib 2", PLATE_WIDTH, RIB_WIDTH, RIB_HEIGHT), x=13.75, y=38.75)
combined = s3d.join(combined, rib1, rib2)
s3d.hole(combined, COUNTERSINK_DIAMETER, on=(13.75, 13.75))
s3d.chamfer(combined, CHAMFER_SIZE, angle=45)
