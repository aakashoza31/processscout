import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 8.0
SLOT_LENGTH = 60.0
SLOT_DEPTH = 6.0
SLOT_TOP_WIDTH = 8.0
SLOT_SIDE_ANGLE = 10.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER_DIST = 1.0

slot_bottom_width = SLOT_TOP_WIDTH + 2 * SLOT_DEPTH * math.tan(math.radians(SLOT_SIDE_ANGLE))
slot_center_y = -(BASE_LENGTH - SLOT_LENGTH) / 2

part = s3d.box("Part", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
slot_tool = s3d.extrude("Dovetail slot", s3d.poly([(-SLOT_TOP_WIDTH / 2, 0), (-slot_bottom_width / 2, -SLOT_DEPTH), (slot_bottom_width / 2, -SLOT_DEPTH), (SLOT_TOP_WIDTH / 2, 0)]), SLOT_DEPTH)
slot_tool = s3d.at(slot_tool, y=slot_center_y, z=BASE_THICKNESS - SLOT_DEPTH)
s3d.cut(part, slot_tool)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(part, boss)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=BASE_THICKNESS + BOSS_HEIGHT))