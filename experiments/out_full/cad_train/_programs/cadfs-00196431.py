import sand3d as s3d

WIDTH = 90.0
HEIGHT = 18.0
THICKNESS = 2.0
SLOT_WIDTH = 72.0
SLOT_HEIGHT = 3.0
HOLE_DIAMETER = 2.5

plate = s3d.extrude("Part", s3d.rect(WIDTH, HEIGHT), THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS, on=plate.face("top").move(x=3.0, y=4.5))
s3d.hole(plate, HOLE_DIAMETER, on=[(-37.5, 4.5), (-31.5, -4.5), (0.0, -4.5), (31.5, -4.5)])