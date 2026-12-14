import sand3d as s3d

HALF_WIDTH = 19.05
HALF_HEIGHT = 15.875
THICKNESS = 12.7
HOLE_DIAMETER = 2.5
HOLE_X = 11.1
HOLE_X_LEFT = -11.0
HOLE_Y_TOP = 13.081
HOLE_Y_BOTTOM = 2.7813
SLOT_X = -12.7
SLOT_RADIUS = 2.25
SLOT_TOP_CENTER = -5.715
SLOT_BOTTOM_CENTER = -10.795

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame((HOLE_X, HOLE_Y_TOP, THICKNESS)), s3d.Frame((HOLE_X_LEFT, HOLE_Y_BOTTOM, THICKNESS)), s3d.Frame((HOLE_X_LEFT, HOLE_Y_TOP, THICKNESS)), s3d.Frame((HOLE_X, HOLE_Y_BOTTOM, THICKNESS))])
slot_length = SLOT_TOP_CENTER - SLOT_BOTTOM_CENTER + 2 * SLOT_RADIUS
slot_center_y = (SLOT_TOP_CENTER + SLOT_BOTTOM_CENTER) / 2
slot_frame = s3d.Frame((SLOT_X, slot_center_y, THICKNESS)).turn(rz=90)
s3d.pocket(plate, s3d.slot(slot_length, 2 * SLOT_RADIUS), on=slot_frame, depth=THICKNESS)