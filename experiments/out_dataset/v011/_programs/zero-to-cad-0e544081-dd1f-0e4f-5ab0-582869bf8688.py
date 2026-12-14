import sand3d as s3d
import math

CHANNEL_LENGTH = 80.0
CHANNEL_BASE = 50.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 4.0
CORNER_FILLET = 2.0
NOTCH_WIDTH = 20.0
NOTCH_DEPTH = 10.0
BOLT_DIAMETER = 5.0
BOLT_HEAD_DIAMETER = 9.0
BOLT_HEAD_DEPTH = 4.0

slope_length = math.sqrt((CHANNEL_BASE / 2) ** 2 + CHANNEL_HEIGHT ** 2)
inner_apex_height = CHANNEL_HEIGHT - WALL_THICKNESS * slope_length / (CHANNEL_BASE / 2)
inner_half_width = (CHANNEL_BASE / 2) * (inner_apex_height - WALL_THICKNESS) / CHANNEL_HEIGHT
outer_profile = s3d.poly([(0, 0), (CHANNEL_BASE / 2, CHANNEL_HEIGHT), (-CHANNEL_BASE / 2, CHANNEL_HEIGHT)])
inner_profile = s3d.poly([(0, WALL_THICKNESS), (inner_half_width, inner_apex_height), (-inner_half_width, inner_apex_height)])
channel = s3d.at(s3d.extrude("channel", outer_profile, CHANNEL_LENGTH), y=-CHANNEL_HEIGHT/2)
inner = s3d.at(s3d.extrude("hollow", inner_profile, CHANNEL_LENGTH-WALL_THICKNESS), y=-CHANNEL_HEIGHT/2, z=WALL_THICKNESS)
s3d.cut(channel, inner)
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_DEPTH + WALL_THICKNESS), x=-NOTCH_WIDTH/2, y=CHANNEL_HEIGHT/2-NOTCH_DEPTH, z=CHANNEL_LENGTH-NOTCH_DEPTH)
s3d.cut(channel, notch)
bolt = s3d.at(s3d.cylinder("bolt_hole", BOLT_DIAMETER, CHANNEL_BASE + 2*WALL_THICKNESS), y=CHANNEL_HEIGHT/2-CHANNEL_HEIGHT/2, z=CHANNEL_LENGTH/2, rx=90)
s3d.cut(channel, bolt)
head = s3d.at(s3d.cylinder("counterbore", BOLT_HEAD_DIAMETER, BOLT_HEAD_DEPTH+WALL_THICKNESS), y=CHANNEL_HEIGHT/2-BOLT_HEAD_DEPTH/2-CHANNEL_HEIGHT/2, z=CHANNEL_LENGTH/2, rx=90)
s3d.cut(channel, head)
s3d.chamfer(channel, CORNER_FILLET, edges="side", angle=20)
