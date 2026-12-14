import sand3d as s3d

OUTER_RADIUS = 44.0
INNER_RADIUS = 39.0
PLATE_THICKNESS = 6.0
MAJOR_HOLE_DIAMETER = 5.5
MINOR_HOLE_DIAMETER = 4.0
MAJOR_LOBE_RADIUS = 8.0
MINOR_LOBE_RADIUS = 6.0

# Mounting-lobe and hole centers, rounded to 0.01 mm from the source coordinates.
MAJOR_CENTERS = [(0.0, 44.0), (19.48, 39.45), (-37.31, -23.32), (39.55, -19.29)]
MINOR_CENTERS = [(38.64, -5.32), (-38.24, 7.67)]
MAJOR_FRAMES = [s3d.Frame((0.0, 44.0, 0.0)), s3d.Frame((19.48, 39.45, 0.0)), s3d.Frame((-37.31, -23.32, 0.0)), s3d.Frame((39.55, -19.29, 0.0))]
MINOR_FRAMES = [s3d.Frame((38.64, -5.32, 0.0)), s3d.Frame((-38.24, 7.67, 0.0))]

part = s3d.extrude("Annular plate", s3d.circle(OUTER_RADIUS * 2), PLATE_THICKNESS)
s3d.hole(part, INNER_RADIUS * 2)
major_lobes = s3d.at(s3d.cylinder("Major mounting lobe", MAJOR_LOBE_RADIUS * 2, PLATE_THICKNESS), on=MAJOR_FRAMES)
minor_lobes = s3d.at(s3d.cylinder("Minor mounting lobe", MINOR_LOBE_RADIUS * 2, PLATE_THICKNESS), on=MINOR_FRAMES)
s3d.join(part, major_lobes, minor_lobes)
s3d.hole(part, MAJOR_HOLE_DIAMETER, on=MAJOR_CENTERS)
s3d.hole(part, MINOR_HOLE_DIAMETER, on=MINOR_CENTERS)
s3d.chamfer(part, 0.8, angle=20)