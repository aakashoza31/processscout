import sand3d as s3d

LENGTH = 88.9
WIDTH = 38.1
HEIGHT = 6.35
WALL_THICKNESS = 2.54
END_RADIUS = 9.525

tray = s3d.box("Tray", LENGTH, WIDTH, HEIGHT)
s3d.pocket(tray, s3d.rect(LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS), depth=HEIGHT - WALL_THICKNESS, on=tray.face("top"))
extension = s3d.at(s3d.cylinder("Circular extension", 2 * END_RADIUS, WALL_THICKNESS), x=-LENGTH / 2)
s3d.join(tray, extension)