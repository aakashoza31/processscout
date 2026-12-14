import sand3d as s3d

PLATE_WIDTH = 69.85
PLATE_HEIGHT = 117.475
SLOT_WIDTH = 9.525
SLOT_HEIGHT = 25.4
HOLE_RADIUS = 2.38
HOLE_OFFSET_Y = 31.75
THICKNESS = 6.35

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=(0, 0))
s3d.hole(plate, HOLE_RADIUS * 2, on=[(0, HOLE_OFFSET_Y), (0, -HOLE_OFFSET_Y)])
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS * 2, on=plate.face("top"))