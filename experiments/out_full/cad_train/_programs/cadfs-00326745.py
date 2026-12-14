import sand3d as s3d

WIDTH = 44.45
HEIGHT = 69.85
CORNER_RADIUS = 6.35
THICKNESS = 1.524
HOLE_RADIUS = 1.905
HOLE_X_INSET = 6.985
HOLE_Y_BOTTOM = 9.525
HOLE_Y_TOP = 60.325
NOTCH_RADIUS = 1.27

plate = s3d.extrude("plate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(2, 2, WIDTH - 2 * HOLE_X_INSET, HOLE_Y_TOP - HOLE_Y_BOTTOM).move(y=(HOLE_Y_BOTTOM + HOLE_Y_TOP - HEIGHT) / 2))
s3d.hole(plate, NOTCH_RADIUS * 2, on=[s3d.Frame((0, -HEIGHT / 2, 0)), s3d.Frame((0, HEIGHT / 2, 0))])
s3d.at(plate, x=0, y=0)