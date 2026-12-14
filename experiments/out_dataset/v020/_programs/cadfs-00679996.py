import sand3d as s3d

OUTER_RADIUS = 9.5
INNER_RADIUS = 7.5
RING_CENTER_X = 10.0
RING_CENTER_Y = -20.0
BODY_HEIGHT = 24.0
PLATE_X_MIN = 6.0
PLATE_X_MAX = 20.0
PLATE_Y_MIN = -38.0
PLATE_Y_MAX = 0.0
MOUNT_HOLE_RADIUS = 1.65
MOUNT_HOLE_Z = 12.0

plate_width = PLATE_X_MAX - PLATE_X_MIN
plate_depth = PLATE_Y_MAX - PLATE_Y_MIN
plate_center_x = (PLATE_X_MIN + PLATE_X_MAX) / 2
plate_center_y = (PLATE_Y_MIN + PLATE_Y_MAX) / 2
x_origin = (RING_CENTER_X - OUTER_RADIUS + PLATE_X_MAX) / 2
y_origin = (PLATE_Y_MIN + PLATE_Y_MAX) / 2
plate = s3d.at(s3d.box("body", plate_width, plate_depth, BODY_HEIGHT), x=plate_center_x - x_origin, y=plate_center_y - y_origin)
boss = s3d.at(s3d.cylinder("boss", 2 * OUTER_RADIUS, BODY_HEIGHT), x=RING_CENTER_X - x_origin, y=RING_CENTER_Y - y_origin)
s3d.join(plate, boss)
s3d.hole(plate, 2 * INNER_RADIUS, on=(RING_CENTER_X - x_origin, RING_CENTER_Y - y_origin))
hole_y_low = PLATE_Y_MIN + 6 - y_origin
hole_y_high = PLATE_Y_MAX - 6 - y_origin
hole_x = plate_center_x - x_origin
hole_frames = [s3d.Frame((hole_x, hole_y_low, MOUNT_HOLE_Z), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((hole_x, hole_y_high, MOUNT_HOLE_Z), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(plate, 2 * MOUNT_HOLE_RADIUS, on=hole_frames)