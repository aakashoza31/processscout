import sand3d as s3d
import math
OUTER_HALF_WIDTH = 7.9375
OUTER_SIDE = 2.0 * OUTER_HALF_WIDTH
PLATE_DEPTH = 6.35
HOLE_APOTHEM = 4.7625
HOLE_CIRCUMRADIUS = 2.0 * HOLE_APOTHEM / math.sqrt(3.0)
HOLE_SIDES = 6
CUTTER_MARGIN = 1.0
plate = s3d.box("Plate", OUTER_SIDE, OUTER_SIDE, PLATE_DEPTH)
cutter = s3d.extrude("Hexagonal cutter", s3d.polygon(HOLE_SIDES, 2.0 * HOLE_CIRCUMRADIUS), PLATE_DEPTH + 2.0 * CUTTER_MARGIN)
cutter = s3d.at(cutter, z=-CUTTER_MARGIN, rz=30)
s3d.cut(plate, cutter)