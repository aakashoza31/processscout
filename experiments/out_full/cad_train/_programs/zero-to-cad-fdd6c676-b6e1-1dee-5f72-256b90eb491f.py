import sand3d as s3d
import math

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
LENGTH = 60.0
SHOULDER_REDUCTION = 10.0
HEMISPHERE_RADIUS = 12.0
HOLE_RADIUS = 2.0
HOLE_SPACING_ANGLE = 30.0
CHAMFER_SIZE = 1.0

bracket = s3d.revolve("Bracket", [(OUTER_RADIUS, 0), (OUTER_RADIUS, LENGTH), (INNER_RADIUS, LENGTH - SHOULDER_REDUCTION), (INNER_RADIUS, SHOULDER_REDUCTION)])
radial_offset = (OUTER_RADIUS + INNER_RADIUS) / 2
hole_x = radial_offset * math.cos(math.radians(HOLE_SPACING_ANGLE))
hole_y = radial_offset * math.sin(math.radians(HOLE_SPACING_ANGLE))
cutter = s3d.at(s3d.cylinder("radial hole tool", 2 * HOLE_RADIUS, 3 * OUTER_RADIUS), x=hole_x, y=hole_y, z=LENGTH / 2, ry=90)
s3d.cut(bracket, cutter)
cutter = s3d.at(s3d.cylinder("radial hole tool", 2 * HOLE_RADIUS, 3 * OUTER_RADIUS), x=hole_x, y=-hole_y, z=LENGTH / 2, ry=90)
s3d.cut(bracket, cutter)
s3d.chamfer(bracket, CHAMFER_SIZE, angle=20)
