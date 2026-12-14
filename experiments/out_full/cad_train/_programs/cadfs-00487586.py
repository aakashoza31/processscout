import sand3d as s3d
OUTER_WIDTH = 50.8
OUTER_HEIGHT = 22.86
CORNER_RADIUS = 2.0
PLATE_THICKNESS = 2.0
HOLE_RADIUS_LEFT = 1.27
HOLE_RADIUS_RIGHT = 1.143
HOLE_X_LEFT = 22.86
HOLE_X_RIGHT = 22.86
HOLE_Y_LEFT = 8.89
HOLE_Y_RIGHT = 9.525
plate = s3d.extrude("rounded_plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
left_holes = s3d.ring(2, HOLE_X_LEFT, start=180, angle=0).move(y=0)
s3d.hole(plate, 2 * HOLE_RADIUS_LEFT, on=[s3d.Frame((-HOLE_X_LEFT, HOLE_Y_LEFT, 0)), s3d.Frame((-HOLE_X_LEFT, -HOLE_Y_LEFT, 0))])
s3d.hole(plate, 2 * HOLE_RADIUS_RIGHT, on=[s3d.Frame((HOLE_X_RIGHT, HOLE_Y_RIGHT, 0)), s3d.Frame((HOLE_X_RIGHT, -HOLE_Y_RIGHT, 0))])
s3d.at(plate, z=0)
