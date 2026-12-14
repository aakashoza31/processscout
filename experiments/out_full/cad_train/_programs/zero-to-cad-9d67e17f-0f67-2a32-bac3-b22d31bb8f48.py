import sand3d as s3d

WIDTH = 100
DEPTH = 80
THICKNESS = 5
BORDER = 5
RECESS_DEPTH = 1
HOLE_D = 1.6
LARGE_HOLE_D = 5
PITCH_X = 12
PITCH_Y = 12

plate = s3d.box("plate", WIDTH, DEPTH, THICKNESS)
s3d.pocket(plate, s3d.rect(WIDTH - 2 * BORDER, DEPTH - 2 * BORDER), depth=RECESS_DEPTH)
s3d.hole(plate, HOLE_D, on=s3d.grid(5, 4, PITCH_X, PITCH_Y, stagger=True))
s3d.hole(plate, LARGE_HOLE_D, on=(-20, -10))