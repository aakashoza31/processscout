import sand3d as s3d

PLATE_WIDTH = 62.0
PLATE_HEIGHT = 40.32
PLATE_THICKNESS = 11.25
CORNER_RADIUS = 3.81
POCKET_WIDTH = 25.0
POCKET_HEIGHT = 9.1
POCKET_DEPTH = 3.2
POCKET_SIDE_X = 1.5018
POCKET_UPPER_Y = 4.55
POCKET_LOWER_Y = -4.55
BAR_DEPTH = 1.25
HOLE_SPACING_FROM_CENTER = 24.2824
HOLE_RADIUS = 2.0
HOLE_Y = 0.5
HOLE_DEPTH = 15.24
HEX_RADIUS = 4.34
HEX_DEPTH = 4.25

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.fillet(plate, CORNER_RADIUS, edges="top bottom")
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=plate.face("top"))
bar_width = POCKET_WIDTH / 2 - POCKET_SIDE_X
bar_height = POCKET_UPPER_Y - POCKET_LOWER_Y
bar_x = -(POCKET_WIDTH / 2 + POCKET_SIDE_X) / 2
bars = s3d.at(s3d.extrude("Recess land", s3d.rect(bar_width, bar_height), BAR_DEPTH), x=bar_x, z=PLATE_THICKNESS - POCKET_DEPTH, on=s3d.grid(1, 2, 0, POCKET_UPPER_Y - POCKET_LOWER_Y))
s3d.join(plate, bars)
hole_frames = s3d.grid(2, 1, 2 * HOLE_SPACING_FROM_CENTER, on=plate.face("top")).move(y=HOLE_Y)
s3d.hole(plate, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=hole_frames)
s3d.hole(plate, HEX_RADIUS * 2, depth=HEX_DEPTH, on=hole_frames)