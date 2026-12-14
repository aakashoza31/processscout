import sand3d as s3d

MAIN_WIDTH = 52.8
MAIN_HEIGHT = 52.8
TAB_WIDTH = 10.0
TAB_HEIGHT = 10.0
THICKNESS = 5.0
PLATE_X = 5.0
PLATE_Y = 0.0
TAB_X = -26.4
TAB_Y = 0.0
CENTRAL_DIAMETER = 25.0
SMALL_DIAMETER = 3.0
CENTRAL_X = 5.0
CENTRAL_Y = -8.62

plate = s3d.extrude("plate", s3d.rect(MAIN_WIDTH, MAIN_HEIGHT), THICKNESS)
s3d.at(plate, x=PLATE_X, y=PLATE_Y)
s3d.hole(plate, CENTRAL_DIAMETER, on=(CENTRAL_X, CENTRAL_Y))
# Four corner mounting holes are symmetric on a 31 mm square pattern.
s3d.hole(plate, SMALL_DIAMETER, on=s3d.grid(2, 2, 31.0, 31.0).move(x=5.0, y=-8.62))
tab = s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), THICKNESS)
s3d.at(tab, x=TAB_X, y=TAB_Y)