import sand3d as s3d
import math

GEAR_RADIUS = 30.0
GEAR_HEIGHT = 40.0
LEAD = GEAR_HEIGHT
TWIST_ANGLE = 360.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 6.0

gear = s3d.cylinder("Gear", 2 * GEAR_RADIUS, GEAR_HEIGHT)
cutter_center_x = GEAR_RADIUS - GROOVE_DEPTH / 2
path = s3d.helix(0, LEAD, GEAR_HEIGHT)
cutter = s3d.sweep("Twisted groove", s3d.rect(GROOVE_WIDTH, GROOVE_DEPTH), path)
cutter = s3d.at(cutter, x=cutter_center_x)
s3d.cut(gear, cutter)