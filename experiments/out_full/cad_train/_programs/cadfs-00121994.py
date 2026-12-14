import sand3d as s3d
PLATE_WIDTH = 36.5 * 2
PLATE_HEIGHT = 58
PLATE_THICKNESS = 1.5
OPENING_WIDTH = 42
OPENING_HEIGHT = 38
OPENING_CENTER_Y = 6.5
HINGE_WIDTH = 3
HINGE_RADIUS = 1.6
HINGE_CENTER_Y = 27
HINGE_CENTER_Z = PLATE_THICKNESS / 2
HINGE_CENTERS_X = (-30, 30)

plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), depth=PLATE_THICKNESS, on=s3d.Frame((0, OPENING_CENTER_Y, PLATE_THICKNESS)))
barrels = s3d.cylinder("hinge barrel", HINGE_RADIUS * 2, HINGE_WIDTH)
barrels = s3d.at(barrels, ry=90, z=HINGE_CENTER_Z)
barrels = s3d.at(barrels, on=s3d.grid(2, 1, 60).move(y=HINGE_CENTER_Y))
s3d.join(plate, barrels)