import sand3d as s3d

PLATE_WIDTH = 55.88
PLATE_HEIGHT = 38.35
SHOULDER_X = 43.56
SHOULDER_Y = 22.86
NECK_X = 17.27
NECK_LEFT_X = 4.57
THICKNESS = 1.6
EXTRUDE_OFFSET = 25.0
CORNER_RADIUS_TOP_LEFT = 4.0
CORNER_RADIUS_SHOULDER = 6.0
HOLE_RADIUS = 1.65
HOLE_Y = 4.7
LEFT_HOLE_X = 3.5
RIGHT_HOLE_X = 52.58
SLOT_WIDTH = 1.2
UPPER_SLOT_Y0 = 34.75
UPPER_SLOT_Y1 = 38.35
LOWER_SLOT_Y0 = 25.25
LOWER_SLOT_Y1 = 26.95
SLOT_X_LEFT = 3.92
SLOT_X_RIGHT = 11.82

plate = s3d.extrude("plate", s3d.poly([
    (0, 0), (0, 35.43), (4.57, 35.43), (4.57, 38.35),
    (17.27, 38.35), (17.27, 35.43), (43.56, 35.43),
    (43.56, 22.86), (55.88, 22.86), (55.88, 0)
], fillet=0), THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(LEFT_HOLE_X, HOLE_Y), (RIGHT_HOLE_X, HOLE_Y)])
slots = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, UPPER_SLOT_Y1 - UPPER_SLOT_Y0), THICKNESS + 2)
s3d.cut(plate, s3d.at(slots, x=SLOT_X_LEFT + SLOT_WIDTH / 2, y=(UPPER_SLOT_Y0 + UPPER_SLOT_Y1) / 2, z=-1), s3d.at(s3d.copy(slots), x=SLOT_X_RIGHT + SLOT_WIDTH / 2, y=(UPPER_SLOT_Y0 + UPPER_SLOT_Y1) / 2, z=-1))
lower = s3d.extrude("lower_slot", s3d.rect(SLOT_WIDTH, LOWER_SLOT_Y1 - LOWER_SLOT_Y0), THICKNESS + 2)
s3d.cut(plate, s3d.at(lower, x=SLOT_X_LEFT + SLOT_WIDTH / 2, y=(LOWER_SLOT_Y0 + LOWER_SLOT_Y1) / 2, z=-1), s3d.at(s3d.copy(lower), x=SLOT_X_RIGHT + SLOT_WIDTH / 2, y=(LOWER_SLOT_Y0 + LOWER_SLOT_Y1) / 2, z=-1))
s3d.transform(plate, x=-PLATE_WIDTH / 2, y=-PLATE_HEIGHT / 2, z=EXTRUDE_OFFSET)
