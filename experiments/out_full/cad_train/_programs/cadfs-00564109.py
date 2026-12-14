import sand3d as s3d

PLATE_HALF_X = 282
PLATE_HALF_Y = 206
PLATE_THICKNESS = 18
HOLE_RADIUS = 2.5
HOLE_DEPTH = 15

plate = s3d.box("Plate", 2 * PLATE_HALF_X, 2 * PLATE_HALF_Y, PLATE_THICKNESS)
s3d.at(plate, z=25)
s3d.hole(plate, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=[(-267, 156), (-247, 156), (-250, -191), (-250, -171), (250, -171), (250, -191), (267, 156), (247, 156)])