import sand3d as s3d

PLATE_RADIUS = 25.6
PLATE_DEPTH = 15.0
EXTENSION_X_MIN = -25.4
EXTENSION_X_MAX = -0.4
EXTENSION_Y_MIN = 10.5
EXTENSION_Y_MAX = 27.5
BOSS_RADIUS = 4.0
HOLE_RADIUS = 2.0

plate = s3d.cylinder("plate", PLATE_RADIUS * 2, PLATE_DEPTH)
extension = s3d.at(s3d.box("extension", EXTENSION_X_MAX - EXTENSION_X_MIN, EXTENSION_Y_MAX - EXTENSION_Y_MIN, PLATE_DEPTH), x=(EXTENSION_X_MIN + EXTENSION_X_MAX) / 2, y=(EXTENSION_Y_MIN + EXTENSION_Y_MAX) / 2)
s3d.join(plate, extension)
bosses = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, PLATE_DEPTH), on=[s3d.Frame((20.0, 23.0, 0)), s3d.Frame((-18.3, -19.5, 0))])
s3d.join(plate, bosses)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(20.0, 23.0), (-18.3, -19.5)])