import sand3d as s3d

PLATE_HALF_WIDTH = 25
PLATE_HALF_LENGTH = 45
PLATE_THICKNESS = 2
PLATE_CORNER_RADIUS = 5
RING_RADIUS = 26.5
WEB_RADIUS = 25
WINDOW_RADIUS = 17.5
WEB_HALF_WIDTH = 5.66
RING_HEIGHT = 1.5
WEB_HEIGHT = 1
SLOT_INNER_X = 19
SLOT_OUTER_X = 20
SLOT_INNER_Y = 33
SLOT_OUTER_Y = 39
END_SLOT_HALF_WIDTH = 4

plate = s3d.extrude("Plate", s3d.rect(2 * PLATE_HALF_WIDTH, 2 * PLATE_HALF_LENGTH, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
slot = s3d.extrude("End slot", s3d.rect(SLOT_OUTER_X - SLOT_INNER_X, SLOT_OUTER_Y - SLOT_INNER_Y), PLATE_THICKNESS + RING_HEIGHT + WEB_HEIGHT + 2)
s3d.cut(plate, s3d.at(slot, x=(SLOT_INNER_X + SLOT_OUTER_X) / 2, y=(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=-1), s3d.at(s3d.copy(slot), x=-(SLOT_INNER_X + SLOT_OUTER_X) / 2, y=(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=-1), s3d.at(s3d.copy(slot), x=(SLOT_INNER_X + SLOT_OUTER_X) / 2, y=-(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=-1), s3d.at(s3d.copy(slot), x=-(SLOT_INNER_X + SLOT_OUTER_X) / 2, y=-(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=-1))
notch = s3d.extrude("End notch", s3d.rect(2 * END_SLOT_HALF_WIDTH, 6), PLATE_THICKNESS + RING_HEIGHT + WEB_HEIGHT + 2)
s3d.cut(plate, s3d.at(notch, y=PLATE_HALF_LENGTH - 3, z=-1), s3d.at(s3d.copy(notch), y=-(PLATE_HALF_LENGTH - 3), z=-1))
rim = s3d.at(s3d.cylinder("Outer circular feature", 2 * RING_RADIUS, RING_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rim)
web = s3d.at(s3d.cylinder("Central web", 2 * WEB_RADIUS, WEB_HEIGHT), z=PLATE_THICKNESS + RING_HEIGHT)
s3d.join(plate, web)
window = s3d.at(s3d.cylinder("Window cutter", 2 * WINDOW_RADIUS, WEB_HEIGHT + 2), z=PLATE_THICKNESS + RING_HEIGHT - 1)
s3d.cut(plate, window)
bar = s3d.at(s3d.extrude("Cross spoke", s3d.rect(2 * WEB_HALF_WIDTH, 2 * WINDOW_RADIUS + 2), WEB_HEIGHT + 2), z=PLATE_THICKNESS + RING_HEIGHT - 1)
s3d.join(plate, bar, s3d.at(s3d.copy(bar), rz=90))