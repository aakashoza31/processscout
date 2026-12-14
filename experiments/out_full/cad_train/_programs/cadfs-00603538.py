import sand3d as s3d
OUTER_RADIUS = 6.75
INNER_RADIUS = 4.5
HOLE_RADIUS = 1.25
MAIN_LENGTH = 15.0
EXTENSION_LENGTH = 10.0
HOLE_DEPTH = 8.0
# Vertices are the source's six-sided outlines, rounded to 0.01 mm and shifted to centre the combined bounding box.
outer = [(-5.93, -3.12), (-0.26, -6.69), (5.67, -3.58), (5.93, 3.12), (0.26, 6.70), (-5.67, 3.58)]
inner = [(-3.72, -2.45), (0.26, -4.46), (3.99, -2.01), (3.74, 2.44), (-0.24, 4.45), (-3.97, 2.00)]
body = s3d.extrude("MainBody", s3d.poly(outer), MAIN_LENGTH)
s3d.at(body, z=EXTENSION_LENGTH)
extension = s3d.extrude("Extension", s3d.poly(inner), EXTENSION_LENGTH)
s3d.join(body, extension)
s3d.hole(body, HOLE_RADIUS * 2, on=body.face("top"), depth=HOLE_DEPTH)