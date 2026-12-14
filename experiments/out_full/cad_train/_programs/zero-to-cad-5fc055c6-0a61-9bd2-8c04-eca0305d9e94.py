import sand3d as s3d
import math
KNOB_OUTER_RADIUS = 35.0
KNOB_HEIGHT = 30.0
WALL_THICKNESS = 5.0
SHAFT_RADIUS = 8.0
TOP_CHAMFER = 2.0
DOVETAIL_DEPTH = 4.0
DOVETAIL_WIDTH = 10.0
DOVETAIL_ANGLE_DEG = 45.0
VENT_SLOT_COUNT = 8
VENT_SLOT_WIDTH = 3.0
VENT_SLOT_HEIGHT = 6.0
base = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
s3d.hole(base, SHAFT_RADIUS * 2)
# Dovetail is a side-entry groove running diametrically through the body.
offset = DOVETAIL_DEPTH * math.tan(math.radians(DOVETAIL_ANGLE_DEG))
dovetail_profile = s3d.poly([(0, 0), (DOVETAIL_DEPTH, offset), (DOVETAIL_DEPTH, DOVETAIL_WIDTH - offset), (0, DOVETAIL_WIDTH)])
dovetail = s3d.extrude("Dovetail cutter", dovetail_profile, KNOB_OUTER_RADIUS * 2, on=s3d.Frame((0, 0, KNOB_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.cut(base, dovetail)
slots = s3d.at(s3d.box("Vent slot cutter", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, WALL_THICKNESS), on=s3d.ring(VENT_SLOT_COUNT, KNOB_OUTER_RADIUS - WALL_THICKNESS / 2))
s3d.cut(base, slots)
s3d.chamfer(base, TOP_CHAMFER, edges="top")