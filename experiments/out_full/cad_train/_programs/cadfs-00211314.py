import sand3d as s3d

WIDTH = 220.98
HEIGHT = 120.65
PLATE_DEPTH = 5.08
RAISED_DEPTH = 5.08
BORDER_HEIGHT = 12.7
SIDE_BORDER_WIDTH = 6.35
HOLE_RADIUS = 1.397
HOLE_X_OFFSET = 12.7
HOLE_Y_OFFSET = 6.35
RELIEF_CENTER_X = 224.155
RELIEF_CENTER_Y = 60.325
RELIEF_RADIUS_X = 9.525
RELIEF_RADIUS_Y = 25.4

plate = s3d.box("plate", WIDTH, HEIGHT, PLATE_DEPTH)
bottom_border = s3d.at(s3d.box("bottom_border", WIDTH, BORDER_HEIGHT, RAISED_DEPTH), y=-(HEIGHT - BORDER_HEIGHT) / 2, z=PLATE_DEPTH)
top_border = s3d.at(s3d.box("top_border", WIDTH, BORDER_HEIGHT, RAISED_DEPTH), y=(HEIGHT - BORDER_HEIGHT) / 2, z=PLATE_DEPTH)
left_border = s3d.at(s3d.box("left_border", SIDE_BORDER_WIDTH, HEIGHT, RAISED_DEPTH), x=-(WIDTH - SIDE_BORDER_WIDTH) / 2, z=PLATE_DEPTH)
s3d.join(plate, bottom_border, top_border, left_border)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(-WIDTH / 2 + HOLE_X_OFFSET, HEIGHT / 2 - HOLE_Y_OFFSET), (-WIDTH / 2 + HOLE_X_OFFSET, -HEIGHT / 2 + HOLE_Y_OFFSET), (WIDTH / 2 - HOLE_X_OFFSET, -HEIGHT / 2 + HOLE_Y_OFFSET), (WIDTH / 2 - HOLE_X_OFFSET, HEIGHT / 2 - HOLE_Y_OFFSET)])
relief = s3d.extrude("relief_tool", s3d.ellipse(RELIEF_RADIUS_X * 2, RELIEF_RADIUS_Y * 2), PLATE_DEPTH + RAISED_DEPTH + 2)
relief = s3d.at(relief, x=RELIEF_CENTER_X - WIDTH / 2, y=RELIEF_CENTER_Y - HEIGHT / 2, z=-1)
s3d.cut(plate, relief)