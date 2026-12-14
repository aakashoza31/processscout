import sand3d as s3d
import math

FLANGE_DIAMETER = 80.0
FLANGE_THICKNESS = 8.0
CHAMFER_HEIGHT = 1.2
TAPER_ANGLE_DEG = 20.0
COUNTERSINK_DIAMETER = 7.0
COUNTERSINK_ANGLE = 82.0
HOLE_PATTERN_RADIUS = 30.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0
CHAMFER_SIZE = 0.8
RECT_WIDTH = 30
RECT_HEIGHT = 10

chamfer_width = CHAMFER_HEIGHT * math.tan(math.radians(TAPER_ANGLE_DEG))
opening = s3d.poly([
    (-RECT_WIDTH / 2 + chamfer_width, -RECT_HEIGHT / 2),
    (RECT_WIDTH / 2 - chamfer_width, -RECT_HEIGHT / 2),
    (RECT_WIDTH / 2, -RECT_HEIGHT / 2 + CHAMFER_HEIGHT),
    (RECT_WIDTH / 2, RECT_HEIGHT / 2 - CHAMFER_HEIGHT),
    (RECT_WIDTH / 2 - chamfer_width, RECT_HEIGHT / 2),
    (-RECT_WIDTH / 2 + chamfer_width, RECT_HEIGHT / 2),
    (-RECT_WIDTH / 2, RECT_HEIGHT / 2 - CHAMFER_HEIGHT),
    (-RECT_WIDTH / 2, -RECT_HEIGHT / 2 + CHAMFER_HEIGHT),
])
plate = s3d.extrude("flange", s3d.circle(FLANGE_DIAMETER), FLANGE_THICKNESS)
opening_tool = s3d.extrude("opening tool", opening, FLANGE_THICKNESS + 2)
s3d.at(opening_tool, z=-1)
s3d.cut(plate, opening_tool)
s3d.hole(plate, COUNTERSINK_DIAMETER, on=s3d.ring(6, HOLE_PATTERN_RADIUS), csk=(FLANGE_THICKNESS, COUNTERSINK_ANGLE))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(plate, boss)