import sand3d as s3d
import math

LONG_LEG_LENGTH = 60.0
SHORT_LEG_LENGTH = 30.0
LEG_WIDTH = 10.0
THICKNESS = 2.0
BEND_ANGLE = 30.0
HOLE_OFFSET_ALONG_LONG = 20.0
HOLE_DIAMETER = 4.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH_FACTOR = 0.5
RIB_LENGTH_FACTOR = 0.2
RIB_HEIGHT_FACTOR = 0.5

rib_width = LEG_WIDTH * RIB_WIDTH_FACTOR
rib_length = LONG_LEG_LENGTH * RIB_LENGTH_FACTOR
rib_height = THICKNESS * RIB_HEIGHT_FACTOR
turn = math.radians(2 * BEND_ANGLE)
rotated_x_max = SHORT_LEG_LENGTH / 2 + SHORT_LEG_LENGTH / 2 * math.cos(turn) + LEG_WIDTH / 2 * math.sin(turn)
rotated_y_min = LEG_WIDTH / 2 - SHORT_LEG_LENGTH / 2 * math.sin(turn) - LEG_WIDTH / 2 * math.cos(turn)
center_x = rotated_x_max / 2
center_y = (LONG_LEG_LENGTH + rotated_y_min) / 2
long_leg = s3d.at(s3d.box("Long leg", LEG_WIDTH, LONG_LEG_LENGTH, THICKNESS), x=LEG_WIDTH / 2 - center_x, y=LONG_LEG_LENGTH / 2 - center_y)
short_leg = s3d.at(s3d.box("Short leg", SHORT_LEG_LENGTH, LEG_WIDTH, THICKNESS), x=SHORT_LEG_LENGTH / 2 - center_x, y=LEG_WIDTH / 2 - center_y, rz=-2 * BEND_ANGLE)
s3d.join(long_leg, short_leg)
s3d.hole(long_leg, HOLE_DIAMETER, on=(LEG_WIDTH / 2 - center_x, HOLE_OFFSET_ALONG_LONG - center_y))
rib = s3d.at(s3d.box("Rib", rib_width, rib_length, rib_height), x=LEG_WIDTH / 2 - center_x, y=LONG_LEG_LENGTH - rib_length - center_y, z=THICKNESS)
s3d.join(long_leg, rib)