import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
CHANNEL_LENGTH = 60.0
CHANNEL_ANGLE = 60.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 8

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
slot_width = OUTER_DIAMETER * math.sin(math.radians(CHANNEL_ANGLE / 2))
cavity_height = CHANNEL_LENGTH - 2 * WALL_THICKNESS
hole_depth = CHANNEL_LENGTH + WALL_THICKNESS

channel = s3d.cylinder("Channel", OUTER_DIAMETER, CHANNEL_LENGTH)
s3d.fillet(channel, FILLET_RADIUS, edges="top")
cavity = s3d.at(s3d.cylinder("interior cavity", 2 * inner_radius, cavity_height), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
slot = s3d.at(s3d.box("channel slot", slot_width, OUTER_DIAMETER * 1.5, CHANNEL_LENGTH + 2), z=-(CHANNEL_LENGTH + 2) / 2)
s3d.cut(channel, slot)
s3d.hole(channel, HOLE_DIAMETER, depth=hole_depth, on=s3d.ring(HOLE_COUNT, inner_radius + WALL_THICKNESS / 2, start=0))