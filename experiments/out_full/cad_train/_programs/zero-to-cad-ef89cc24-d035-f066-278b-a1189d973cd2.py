import sand3d as s3d
import math

TROUGH_LENGTH = 80.0
INNER_RADIUS_START = 25.0
DIVERGE_ANGLE_DEG = 30.0
WALL_THICKNESS = 3.0
CHAMFER_DIST = 1.0
BOSS_DIAMETER = 12.0
BOSS_DEPTH = 6.0
BOLT_HOLE_DIAMETER = 4.0

inner_radius_end = INNER_RADIUS_START + math.tan(math.radians(DIVERGE_ANGLE_DEG)) * TROUGH_LENGTH
outer_radius_start = INNER_RADIUS_START + WALL_THICKNESS
outer_radius_end = inner_radius_end + WALL_THICKNESS
mid_z = TROUGH_LENGTH / 2
outer_radius_mid = outer_radius_start + (outer_radius_end - outer_radius_start) * (mid_z / TROUGH_LENGTH)
trough = s3d.revolve("trough", [(INNER_RADIUS_START, 0), (outer_radius_start, 0), (outer_radius_end, TROUGH_LENGTH), (inner_radius_end, TROUGH_LENGTH)])
s3d.chamfer(trough, CHAMFER_DIST)
cut_length = BOSS_DEPTH + WALL_THICKNESS * 2
boss_tool = s3d.at(s3d.cylinder("boss_tool", BOSS_DIAMETER, cut_length), x=outer_radius_mid, z=mid_z, ry=90)
s3d.cut(trough, boss_tool)