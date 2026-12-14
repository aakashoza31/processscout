import sand3d as s3d
import math

SIDE = 50.8
DEPTH = 25.4
CENTER_HOLE_DIAMETER = 38.1
OUTER_FILLET_RADIUS = 3.175
BOTTOM_CHAMFER = 0.635
SIDE_HOLE_RADIUS = 7.36
SIDE_HOLE_CORNER_RADIUS = 0.254
SIDE_HOLE_CENTER_Z = -12.7
SIDE_HOLE_SIDES = 6

body = s3d.box("Body", SIDE, SIDE, DEPTH)
s3d.chamfer(body, BOTTOM_CHAMFER, edges="bottom", angle=80)
s3d.fillet(body, OUTER_FILLET_RADIUS, edges="top")
s3d.hole(body, CENTER_HOLE_DIAMETER)
passage = s3d.extrude("Side passage", s3d.polygon(SIDE_HOLE_SIDES, SIDE_HOLE_RADIUS * 2), SIDE, both=True)
passage = s3d.fillet(passage, SIDE_HOLE_CORNER_RADIUS)
passage = s3d.at(passage, x=0, y=0, z=DEPTH / 2 + SIDE_HOLE_CENTER_Z, ry=90, anchor="center")
s3d.cut(body, passage)