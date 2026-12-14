import sand3d as s3d

PLATE_WIDTH = 170.0
PLATE_HEIGHT = 230.0
PLATE_THICKNESS = 5.0
LARGE_HOLE_RADIUS = 3.0
SMALL_HOLE_RADIUS = 2.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
large_holes = s3d.grid(2, 2, 35, 35).move(x=-40, y=91)
large_holes += s3d.grid(2, 2, 35, 35).move(x=40, y=91)
large_holes += s3d.grid(2, 2, 35, 35).move(x=40, y=16)
large_holes += s3d.grid(2, 2, 35, 35).move(x=-40, y=16)
large_holes += s3d.grid(2, 2, 35, 35).move(x=-55, y=36)
large_holes += s3d.grid(2, 2, 35, 35).move(x=55, y=36)
large_holes += s3d.grid(2, 2, 35, 35).move(x=-55, y=-74)
large_holes += s3d.grid(2, 2, 35, 35).move(x=55, y=-74)
large_holes += [(22.35, -36.5), (-22.35, -36.5)]
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS, on=large_holes)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=s3d.grid(2, 2, 24, 40).move(y=36))