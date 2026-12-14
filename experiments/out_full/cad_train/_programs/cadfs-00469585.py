import sand3d as s3d

SIDE = 20
CUT_DEPTH = 1
CIRCLE_RADIUS = 2.6
SMALL_CIRCLE_RADIUS = 2.3

body = s3d.box("Body", SIDE, SIDE, SIDE)
triangle = s3d.extrude("triangle cutter", s3d.poly([(-10, 10), (10, -10), (10, 10)]), CUT_DEPTH)
triangle = s3d.at(triangle, x=0, y=-SIDE / 2, z=0, rx=-90)
s3d.cut(body, triangle)

# Centres of the four circular marks, mapped from the source sketch onto the centred -Y face.
CIRCLE_CENTRES = [(0, 0), (5.13, -5.13), (4.81, 4.81), (-5.12, 5.12)]
s3d.hole(body, 2 * CIRCLE_RADIUS, depth=CUT_DEPTH, on=[s3d.Frame((0, -10, 0), normal=(0, 1, 0)), s3d.Frame((5.13, -10, -5.13), normal=(0, 1, 0)), s3d.Frame((4.81, -10, 4.81), normal=(0, 1, 0)), s3d.Frame((-5.12, -10, 5.12), normal=(0, 1, 0))])