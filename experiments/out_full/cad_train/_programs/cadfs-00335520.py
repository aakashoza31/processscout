import sand3d as s3d

OUTER_RADIUS = 127
DISC_THICKNESS = 38.1
HOLE_DIAMETER = 9.525

disc = s3d.cylinder("Disc", 2 * OUTER_RADIUS, DISC_THICKNESS)
s3d.hole(disc, HOLE_DIAMETER)
