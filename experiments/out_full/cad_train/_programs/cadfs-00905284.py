import sand3d as s3d

PLATE_LENGTH = 150.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 6.0
CORNER_RADIUS = 5.0
MARK_HEIGHT = 3.0
TEXT_SIZE = 19.05
SLOT_X0 = 28.55
SLOT_X1 = 48.35
SLOT_Y = -3.28
SLOT_DEPTH = 5.0
BAR_COUNT = 4
BAR_WIDTH = 3.0
BAR_LENGTH = 24.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
bars = s3d.extrude("bar", s3d.rect(BAR_WIDTH, BAR_LENGTH), MARK_HEIGHT)
bars = s3d.at(bars, y=-PLATE_WIDTH / 2 + BAR_LENGTH / 2 + 1.0, z=PLATE_THICKNESS)
bars = s3d.at(bars, on=s3d.grid(BAR_COUNT, 1, PLATE_LENGTH / (BAR_COUNT + 1)))
s3d.join(plate, bars)

diii = s3d.extrude("DIII", s3d.text("DIII", TEXT_SIZE), MARK_HEIGHT)
diii = s3d.at(diii, x=-PLATE_LENGTH / 2 + 7.0 + TEXT_SIZE * 0.67, y=-15.0, z=PLATE_THICKNESS)
s3d.join(plate, diii)

re = s3d.extrude("RE", s3d.text("RE", TEXT_SIZE), MARK_HEIGHT)
re = s3d.at(re, x=36.63 + TEXT_SIZE * 0.67, y=5.0, z=PLATE_THICKNESS)
s3d.join(plate, re)

relief = s3d.box("relief", SLOT_X1 - SLOT_X0, SLOT_Y + PLATE_WIDTH / 2, SLOT_DEPTH)
relief = s3d.at(relief, x=(SLOT_X0 + SLOT_X1) / 2, y=(SLOT_Y - PLATE_WIDTH / 2) / 2, z=PLATE_THICKNESS / 2 + MARK_HEIGHT / 2 - SLOT_DEPTH / 2)
s3d.cut(plate, relief)