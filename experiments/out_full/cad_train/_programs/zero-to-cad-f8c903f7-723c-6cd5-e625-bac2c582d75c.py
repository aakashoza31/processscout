import sand3d as s3d
import math
OUTER_DIAMETER = 60.0
INNER_DIAMETER = 30.0
LENGTH = 30.0
SPLIT_GAP = 2.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_PATTERN_ROWS = 2
HOLE_PATTERN_COLS = 2
HOLE_SPACING = 12.0
part = s3d.tube("split clamp", OUTER_DIAMETER, INNER_DIAMETER, LENGTH)
slot = s3d.at(s3d.box("split slot", LENGTH + 2, SPLIT_GAP, OUTER_DIAMETER), x=OUTER_DIAMETER / 2, z=-OUTER_DIAMETER / 2)
s3d.cut(part, slot)
s3d.chamfer(part, CHAMFER_DIST, angle=1.0)