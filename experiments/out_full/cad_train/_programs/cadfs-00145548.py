import sand3d as s3d

LENGTH = 25.4
WIDTH = 5.08
DEPTH = 5.08
HOLE_DIAMETER = 2.54

body = s3d.extrude("rounded_link", s3d.slot(LENGTH, WIDTH), DEPTH)
s3d.hole(body, HOLE_DIAMETER, on=[(-LENGTH / 2 + WIDTH / 2, 0), (LENGTH / 2 - WIDTH / 2, 0)])