import sand3d as s3d
import math

WIDTH = 60.0
DEPTH = 20.0
LENGTH = 80.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 8.0
HOLE_DIAMETER = 4.0
HOLE_COUNTERBORE_DIAMETER = 6.5
HOLE_COUNTERBORE_DEPTH = 2.5
CHAMFER = 0.8

body = s3d.at(s3d.box("Part", WIDTH, DEPTH, LENGTH), z=LENGTH / 2)
pocket = s3d.at(s3d.box("top pocket", SLOT_WIDTH, SLOT_DEPTH, SLOT_DEPTH + CHAMFER + 1.0), z=LENGTH - SLOT_DEPTH / 2)
body = s3d.cut(body, pocket)
s3d.hole(body, HOLE_DIAMETER, on=[(-20.0, -5.0), (0.0, -5.0), (20.0, -5.0)])
csk_depth = ((HOLE_COUNTERBORE_DIAMETER - HOLE_DIAMETER) / 2) / math.tan(math.radians(HOLE_COUNTERBORE_DEPTH / 2))
csk = s3d.at(s3d.cone("countersink", HOLE_COUNTERBORE_DIAMETER, csk_depth, d2=HOLE_DIAMETER), z=LENGTH - csk_depth)
body = s3d.cut(body, s3d.at(csk, x=-20.0, y=-5.0), s3d.at(s3d.copy(csk), x=0.0, y=-5.0), s3d.at(s3d.copy(csk), x=20.0, y=-5.0))
s3d.chamfer(body, CHAMFER)
