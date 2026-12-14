import sand3d as s3d

HALF_WIDTH = 50
HALF_HEIGHT = 50
MIDDLE_Z = 100
FAR_Z = 200
MIDDLE_CENTER_Y = -12.5
FAR_CENTER_Y = -25
MIDDLE_RADIUS_Y = 37.5
FAR_RADIUS_Y = 25
LOFT_THICKNESS = 1

base = s3d.at(s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), on=s3d.Frame((0, 0, 0)))
middle = s3d.at(s3d.ellipse(2 * HALF_WIDTH, 2 * MIDDLE_RADIUS_Y), on=s3d.Frame((0, MIDDLE_CENTER_Y, MIDDLE_Z)))
far = s3d.at(s3d.ellipse(2 * HALF_WIDTH, 2 * FAR_RADIUS_Y), on=s3d.Frame((0, FAR_CENTER_Y, FAR_Z)))
loft = s3d.loft("LoftShell", base, middle, far)
s3d.shell(loft, LOFT_THICKNESS)