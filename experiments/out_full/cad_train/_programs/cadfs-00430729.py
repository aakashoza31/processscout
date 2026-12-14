import sand3d as s3d

PLATE_WIDTH = 127.0
PLATE_HEIGHT = 304.8
PLATE_DEPTH = 5.08
HOLE_DIAMETER = 27.432
SLOT_RADIUS = 19.05
SLOT_BOTTOM_Y = -266.7
SLOT_SPRING_Y = -247.65
SLOT_TOP_Y = -228.6
SLOT_LEFT_X = 31.75
SLOT_RIGHT_X = 95.25
SLOT_TOP_LEFT_X = 50.8
SLOT_TOP_RIGHT_X = 76.2

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_DEPTH, both=True)
s3d.hole(plate, HOLE_DIAMETER, on=(0, (PLATE_HEIGHT / 2) + (-38.1)))
slot_profile = s3d.poly([
    (SLOT_LEFT_X - PLATE_WIDTH / 2, SLOT_BOTTOM_Y + PLATE_HEIGHT / 2),
    (SLOT_RIGHT_X - PLATE_WIDTH / 2, SLOT_BOTTOM_Y + PLATE_HEIGHT / 2),
    (SLOT_RIGHT_X - PLATE_WIDTH / 2, SLOT_SPRING_Y + PLATE_HEIGHT / 2),
    s3d.arc(center=(SLOT_TOP_RIGHT_X - PLATE_WIDTH / 2, SLOT_SPRING_Y + PLATE_HEIGHT / 2), r=SLOT_RADIUS, start=0, end=90),
    (SLOT_TOP_LEFT_X - PLATE_WIDTH / 2, SLOT_TOP_Y + PLATE_HEIGHT / 2),
    s3d.arc(center=(SLOT_TOP_LEFT_X - PLATE_WIDTH / 2, SLOT_SPRING_Y + PLATE_HEIGHT / 2), r=SLOT_RADIUS, start=90, end=180),
])
slot_tool = s3d.extrude("Slot cutter", slot_profile, PLATE_DEPTH + 4.0, both=True)
s3d.cut(plate, slot_tool)
s3d.at(plate, z=PLATE_DEPTH / 2)
