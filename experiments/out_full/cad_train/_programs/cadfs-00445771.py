import sand3d as s3d
import math

OUTER_RADIUS = 200.0
OCTAGON_VERTEX = 82.84
TOP_THICKNESS = 5.0
OVERALL_DEPTH = 50.0
TOP_OPENING_INSET = 50.0
LOWER_OPENING_INSET = 5.0

OCTAGON_DIAMETER = 2 * math.sqrt(OUTER_RADIUS ** 2 + OCTAGON_VERTEX ** 2)
LOWER_OPENING_DIAMETER = OCTAGON_DIAMETER * (1 - LOWER_OPENING_INSET / (OUTER_RADIUS * math.sin(math.pi / 8)))
TOP_OPENING_DIAMETER = OCTAGON_DIAMETER * (1 - TOP_OPENING_INSET / (OUTER_RADIUS * math.sin(math.pi / 8)))
outer_profile = s3d.polygon(8, OCTAGON_DIAMETER)
base = s3d.at(s3d.extrude("lower_ring", outer_profile, OVERALL_DEPTH - TOP_THICKNESS), rz=22.5)
lower_cutter = s3d.at(s3d.extrude("lower_opening_tool", s3d.polygon(8, LOWER_OPENING_DIAMETER), OVERALL_DEPTH - TOP_THICKNESS), rz=22.5)
s3d.cut(base, lower_cutter)
ledge = s3d.at(s3d.extrude("top_ledge", outer_profile, TOP_THICKNESS), rz=22.5, z=OVERALL_DEPTH - TOP_THICKNESS)
top_cutter = s3d.at(s3d.extrude("top_opening_tool", s3d.polygon(8, TOP_OPENING_DIAMETER), TOP_THICKNESS), rz=22.5, z=OVERALL_DEPTH - TOP_THICKNESS)
s3d.cut(ledge, top_cutter)
s3d.join(base, ledge)