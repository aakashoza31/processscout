import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
LENGTH = 100.0
BOSS_WIDTH = 20.0
BOSS_HEIGHT = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 6.0
EDGE_CLEARANCE = 10.0
CHAMFER_DISTANCE = 0.5
OVERLAP = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
hole_spacing = (LENGTH - 2 * EDGE_CLEARANCE) / 8
countersink_depth = ((COUNTERSINK_DIAMETER - HOLE_DIAMETER) / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
x_offset = (OUTER_DIAMETER / 2 + BOSS_WIDTH - OVERLAP) / 2

body = s3d.tube("body", OUTER_DIAMETER, inner_radius * 2, LENGTH)
boss = s3d.box("boss", BOSS_WIDTH, BOSS_HEIGHT, LENGTH)
boss = s3d.at(boss, x=OUTER_DIAMETER / 2 + BOSS_WIDTH / 2 - OVERLAP - x_offset)
body = s3d.at(body, x=-x_offset)
s3d.join(body, boss)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=20)
hole_frames = s3d.grid(1, 9, 0, hole_spacing, on=s3d.Frame((OUTER_DIAMETER / 2 + BOSS_WIDTH - OVERLAP - x_offset, 0, LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(body, HOLE_DIAMETER, on=hole_frames, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))