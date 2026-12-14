import sand3d as s3d

MAJOR_RADIUS = 43.46
MINOR_RADIUS = 27.02
HOLE_RADIUS = 3.47
DEPTH = 19.05

plate = s3d.extrude("EllipticalPlate", s3d.ellipse(2 * MINOR_RADIUS, 2 * MAJOR_RADIUS), DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS)