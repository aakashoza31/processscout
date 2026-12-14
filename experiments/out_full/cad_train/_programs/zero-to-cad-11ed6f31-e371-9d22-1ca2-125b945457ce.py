import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 4.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0
EDGE_RELIEF_ANGLE_DEG = 30.0
HOLE_DIAMETER = 5.0
HOLE_MARGIN = 8.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_PITCH = 20.0
RIB_HEIGHT = PLATE_THICKNESS
CHAMFER_DISTANCE = PLATE_THICKNESS * math.tan(math.radians(EDGE_RELIEF_ANGLE_DEG))

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS), z=PLATE_THICKNESS)
slot_tool = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT), z=0)
s3d.cut(plate, slot_tool)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS * 2)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_MARGIN, PLATE_WIDTH - 2 * HOLE_MARGIN))
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT), z=0)
ribs = s3d.at(ribs, on=s3d.grid(1, 2, 0, RIB_PITCH).move(y=-RIB_PITCH / 4))
s3d.join(plate, ribs)