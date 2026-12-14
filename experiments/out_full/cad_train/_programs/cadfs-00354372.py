import sand3d as s3d

THICKNESS = 25.4
POCKET_DIAMETER = 42.93
POCKET_X = -1.17
POCKET_Y = 1.54
POCKET_DEPTH = 10.16

# Vertices of the pentagonal sketch, translated by its bounding-box centre.
PENTAGON = [(39.25, -3.22), (5.88, -39.83), (-39.25, -19.41), (-33.78, 29.83), (14.74, 39.83)]

plate = s3d.extrude("pentagonal prism", s3d.poly(PENTAGON), THICKNESS)
s3d.hole(plate, POCKET_DIAMETER, depth=POCKET_DEPTH, on=plate.face("top").move(x=POCKET_X, y=POCKET_Y))