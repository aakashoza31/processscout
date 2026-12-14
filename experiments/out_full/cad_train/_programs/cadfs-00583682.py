import sand3d as s3d
import math

PLATE_WIDTH = 152.4
PLATE_HEIGHT = 114.3
PLATE_THICKNESS = 12.7
PLATE_OFFSET = 25.4
BAR_RADIUS = 12.7
BAR_LENGTH_X = 63.32
BAR_LENGTH_Y = 63.32
BAR_HEIGHT = 38.1

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
bar_length = math.sqrt(BAR_LENGTH_X**2 + BAR_LENGTH_Y**2) + 2 * BAR_RADIUS
bar = s3d.extrude("RoundedBar", s3d.slot(bar_length, 2 * BAR_RADIUS), BAR_HEIGHT)
s3d.at(bar, rz=45, z=PLATE_THICKNESS)