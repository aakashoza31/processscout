import sand3d as s3d
OUTER_RADIUS = 1.75
BODY_LENGTH = 26.0
END_CHAMFER = 0.2
HOLE_DIAMETER = 2.1
HOLE_SPACING_FROM_CENTER = 8.0
body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_LENGTH)
s3d.chamfer(body, END_CHAMFER, edges="top bottom", angle=30)
hole_frames = [s3d.Frame((0, 0, BODY_LENGTH / 2 - HOLE_SPACING_FROM_CENTER), normal=(1, 0, 0)), s3d.Frame((0, 0, BODY_LENGTH / 2 + HOLE_SPACING_FROM_CENTER), normal=(1, 0, 0))]
s3d.hole(body, HOLE_DIAMETER, on=hole_frames)