import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80.0
BASE_THICKNESS = 10.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 8.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_SIZE = 1.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = BASE_THICKNESS
HEX_RADIUS = HEX_FLAT_TO_FLAT / (2 * math.cos(math.radians(30)))
HEX_DIAMETER = 2 * HEX_RADIUS
RIB_DIAMETER = HEX_DIAMETER - 2 * RIB_WIDTH
COUNTERSINK_DEPTH = (COUNTERSINK_DIAMETER - HOLE_DIAMETER) / 2 / math.tan(math.radians(COUNTERSINK_ANGLE / 2))

base = s3d.extrude("Base", s3d.polygon(6, HEX_DIAMETER), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
rib = s3d.extrude("UndersideRib", s3d.polygon(6, RIB_DIAMETER), RIB_HEIGHT)
rib = s3d.at(rib, z=-RIB_HEIGHT)
s3d.chamfer(rib, CHAMFER_SIZE, edges="side")
s3d.join(base, rib)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=0)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_THICKNESS, on=s3d.ring(6, HEX_RADIUS).move(z=BOSS_HEIGHT))
s3d.hole(base, HOLE_DIAMETER, depth=BASE_THICKNESS, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=s3d.ring(6, HEX_RADIUS).move(z=BOSS_HEIGHT))
slot = s3d.box("SlotTool", SLOT_DEPTH, SLOT_LENGTH, SLOT_WIDTH)
slot = s3d.at(slot, x=HEX_RADIUS * 0.75 - SLOT_DEPTH / 2, z=BASE_THICKNESS / 2 - SLOT_WIDTH / 2)
s3d.cut(base, slot)
s3d.chamfer(base, 0.8, angle=30, edges="top")