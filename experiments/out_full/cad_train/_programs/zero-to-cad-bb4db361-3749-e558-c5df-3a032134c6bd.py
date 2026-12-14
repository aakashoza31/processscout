import sand3d as s3d

PLATE_SIZE = 80
PLATE_THICKNESS = 5
BAR_WIDTH = 12
BAR_LENGTH = 48
BAR_THICKNESS = 7
HOLE_D = 6

plate = s3d.extrude("plate", s3d.rect(PLATE_SIZE, PLATE_SIZE), PLATE_THICKNESS)
s3d.hole(plate, HOLE_D, on=[(0, -28), (18, -24), (0, -20)])
s3d.chamfer(plate, 1, edges="top")
bar = s3d.at(s3d.extrude("bar", s3d.rect(BAR_WIDTH, BAR_LENGTH), BAR_THICKNESS), x=18, y=44, z=PLATE_THICKNESS)
s3d.join(plate, bar)
