import sand3d as s3d
import math
LENGTH = 100.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
THICKNESS = 6.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0
HOLE_COUNT = 4
CHAMFER_ANGLE = 30.0
CHAMFER_DISTANCE = THICKNESS * math.tan(math.radians(CHAMFER_ANGLE))
INNER_WIDTH = CHANNEL_WIDTH - THICKNESS
INNER_HEIGHT = CHANNEL_HEIGHT - 2 * THICKNESS
HOLE_DEPTH = RIB_HEIGHT - 2.0
channel = s3d.extrude("channel", s3d.rect(CHANNEL_WIDTH, CHANNEL_HEIGHT), LENGTH)
opening = s3d.at(s3d.box("opening", INNER_WIDTH, INNER_HEIGHT, LENGTH), x=THICKNESS / 2)
s3d.cut(channel, opening)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, LENGTH), x=THICKNESS / 2 + RIB_THICKNESS / 2, y=-CHANNEL_HEIGHT / 2 + THICKNESS + RIB_HEIGHT / 2)
s3d.join(channel, rib)
# The source's end chamfers affect the four long-width edges at each end.
s3d.hole(channel, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(y=CHANNEL_HEIGHT / 2, z=LENGTH / 2).turn(rx=90))