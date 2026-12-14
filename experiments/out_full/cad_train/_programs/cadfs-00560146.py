import sand3d as s3d

PROFILE_WIDTH = 593.7
PROFILE_DEPTH = 54.49
THICKNESS = 3.0
HOLE_RADIUS = 1.25
# Centred XY outline vertices, rounded to 0.01 mm from the source sketch.
PROFILE_POINTS = [(271.85, -27.24), (296.85, -0.76), (268.85, -0.76), (268.85, 27.24), (-268.85, 27.24), (-268.85, -0.76), (-296.85, -0.76), (-271.85, -27.24)]
# Centred XY hole centres, rounded to 0.01 mm from the source sketch.
HOLE_CENTRES = [(-256.85, 15.24), (-140.52, 15.24), (0.0, 15.24), (140.52, 15.24), (256.85, 15.24)]
plate = s3d.extrude("profile", s3d.poly(PROFILE_POINTS), 2 * THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTRES[0])
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTRES[1])
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTRES[2])
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTRES[3])
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTRES[4])