import sand3d as s3d

WIDTH = 80
DEPTH = 80
THICKNESS = 5
TAB_WIDTH = 20
TAB_LENGTH = 20
HOLE_D = 3.5
SLOT_LENGTH = 60
SLOT_WIDTH = 5
PITCH_X = 10
PITCH_Y = 10

plate = s3d.extrude("plate", s3d.rect(WIDTH, 60), THICKNESS)
tab = s3d.at(s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_LENGTH), THICKNESS), y=-40)
s3d.join(plate, tab)
s3d.hole(plate, HOLE_D, on=s3d.grid(7, 2, PITCH_X, PITCH_Y).move(y=20))
s3d.hole(plate, HOLE_D, on=s3d.grid(6, 2, PITCH_X, PITCH_Y).move(y=-20))
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS)