import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 40
PLATE_THICKNESS = 1
PLATE_OFFSET = 25
SMALL_RADIUS = 6
LARGE_RADIUS = 18
RAISED_HEIGHT = 1

part = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
pads = s3d.at(s3d.cylinder("raised pads", SMALL_RADIUS * 2, RAISED_HEIGHT), z=PLATE_THICKNESS)
pads = s3d.at(pads, on=[s3d.Frame((-37, 0, 0)), s3d.Frame((-25, 12, 0)), s3d.Frame((-13, 0, 0)), s3d.Frame((-25, -12, 0))])
large_pad = s3d.at(s3d.cylinder("large raised pad", LARGE_RADIUS * 2, RAISED_HEIGHT), x=25, y=0, z=PLATE_THICKNESS)
s3d.join(part, pads, large_pad)
