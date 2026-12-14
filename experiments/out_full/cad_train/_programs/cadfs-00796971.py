import sand3d as s3d

LENGTH = 99.0
BASE_RADIUS = 20.0
WALL_RADIUS = 16.0
INSIDE_RADIUS = 15.0
BASE_THICKNESS = 2.0
WALL_HEIGHT = 8.0
WALL_THICKNESS = WALL_RADIUS - INSIDE_RADIUS

tray = s3d.extrude("Tray", s3d.slot(LENGTH + 2 * BASE_RADIUS, 2 * BASE_RADIUS), BASE_THICKNESS)
body = s3d.at(s3d.extrude("Body", s3d.slot(LENGTH + 2 * WALL_RADIUS, 2 * WALL_RADIUS), WALL_HEIGHT), z=BASE_THICKNESS)
s3d.join(tray, body)
cavity = s3d.at(s3d.extrude("Cavity", s3d.slot(LENGTH + 2 * INSIDE_RADIUS, 2 * INSIDE_RADIUS), WALL_HEIGHT + 1.0), z=BASE_THICKNESS)
s3d.cut(tray, cavity)
notch = s3d.box("WallNotch", 2.0, 3.0, 6.0)
notches = s3d.at(notch, on=s3d.grid(2, 2, LENGTH + 14.0, 2 * (INSIDE_RADIUS + WALL_THICKNESS / 2.0)), z=8.01)
s3d.cut(tray, notches)