import sand3d as s3d
import math

OUTER_RADIUS = 13.0
INNER_RADIUS = 2.1
BODY_DEPTH = 10.0
CHAMFER_WIDTH = 2.7

body = s3d.tube("ChamferedWheel", OUTER_RADIUS * 2, INNER_RADIUS * 2, BODY_DEPTH)
chamfer_axial = CHAMFER_WIDTH * math.sin(math.radians(45.0))
chamfer_radial = CHAMFER_WIDTH * math.cos(math.radians(45.0))
front_hole_diameter = (INNER_RADIUS + chamfer_radial) * 2
s3d.cut(body, s3d.at(s3d.cone("chamfer_tool", front_hole_diameter, chamfer_axial, d2=INNER_RADIUS * 2), z=BODY_DEPTH - chamfer_axial))