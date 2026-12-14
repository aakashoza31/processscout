import sand3d as s3d
import math

RAIL_LENGTH = 100.0
BASE_WIDTH = 50.0
HEIGHT = 30.0
CHANNEL_WIDTH = 20.0
CHANNEL_DEPTH = 5.0
HOLE_DIAMETER = 8.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING = 20.0
EDGE_CHAMFER = 1.0

rail = s3d.extrude("rail", s3d.poly([(-BASE_WIDTH / 2, 0), (BASE_WIDTH / 2, 0), (0, HEIGHT)]), RAIL_LENGTH)
channel = s3d.at(s3d.box("channel", CHANNEL_DEPTH, CHANNEL_WIDTH, RAIL_LENGTH), x=BASE_WIDTH / 2 - CHANNEL_DEPTH / 2, z=-RAIL_LENGTH / 2)
s3d.cut(rail, channel)
# The source points that survive are four points on the positive-y half of the triangular end profile.
# Their x coordinates are -40, -20, 0, and 20; y is 20.
HOLE_Y = BASE_WIDTH / 2 - EDGE_CHAMFER - HOLE_DIAMETER / 2
frames = [s3d.Frame((x, HOLE_Y, RAIL_LENGTH)) for x in (-40.0, -20.0, 0.0, 20.0)]
s3d.hole(rail, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=frames)
s3d.transform(rail, x=0, y=-HEIGHT / 2, z=0)