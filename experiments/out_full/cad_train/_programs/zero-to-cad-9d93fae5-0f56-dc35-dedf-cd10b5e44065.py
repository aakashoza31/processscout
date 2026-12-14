import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 60.0
WALL_THICKNESS = 2.0
CHANNEL_LENGTH = 80.0
CORNER_CHAMFER = 1.0
TAB_THICKNESS = 3.0
TAB_WIDTH = 15.0
TAB_HEIGHT = 20.0
HOLE_DIAMETER = 4.0
HOLE_RADIUS = (HEX_FLAT_TO_FLAT / 2) - WALL_THICKNESS - HOLE_DIAMETER / 2

OUTER_RADIUS = HEX_FLAT_TO_FLAT / 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS / math.cos(math.pi / 6)
CUTTER_EXTRA = WALL_THICKNESS + CORNER_CHAMFER
FACE_ANGLE = 30
FACE_CENTER_DISTANCE = OUTER_RADIUS * math.cos(math.pi / 6)
TAB_CENTER_DISTANCE = FACE_CENTER_DISTANCE + TAB_THICKNESS / 2

channel = s3d.extrude("Channel", s3d.polygon(6, 2 * OUTER_RADIUS), CHANNEL_LENGTH)
s3d.chamfer(channel, CORNER_CHAMFER, edges="top")
s3d.chamfer(channel, CORNER_CHAMFER, edges="side")
cavity = s3d.at(s3d.extrude("Cavity", s3d.polygon(6, 2 * INNER_RADIUS), CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
tab = s3d.at(s3d.box("MountingTab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=TAB_CENTER_DISTANCE * math.cos(math.radians(FACE_ANGLE)), y=TAB_CENTER_DISTANCE * math.sin(math.radians(FACE_ANGLE)), z=(CHANNEL_LENGTH - TAB_HEIGHT) / 2, rz=FACE_ANGLE)
s3d.join(channel, tab)
s3d.hole(channel, HOLE_DIAMETER, depth=CHANNEL_LENGTH + CUTTER_EXTRA, on=s3d.ring(6, HOLE_RADIUS))