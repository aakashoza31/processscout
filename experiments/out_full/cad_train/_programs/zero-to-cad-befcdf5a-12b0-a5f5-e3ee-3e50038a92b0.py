import sand3d as s3d
import math

MODULE = 2.0
NUM_TEETH = 18
PRESSURE_ANGLE_DEG = 20.0
THICKNESS = 10.0
BORE_DIAMETER = 6.0
KEYWAY_WIDTH = 3.0
KEYWAY_DEPTH = 4.0
KEYWAY_LENGTH = 12.0
CUT_SLOT_WIDTH = 2.0
CUT_SLOT_LENGTH = 30.0
CUT_SLOT_DEPTH = 5.0
CHAMFER_DISTANCE = 0.2

gear = s3d.gear("gear", NUM_TEETH, MODULE, THICKNESS, bore=BORE_DIAMETER, angle=PRESSURE_ANGLE_DEG)
slot_tool = s3d.extrude("slot_tool", s3d.rect(CUT_SLOT_WIDTH, CUT_SLOT_LENGTH), THICKNESS + MODULE, both=True)
s3d.cut(gear, s3d.at(slot_tool, on=s3d.ring(4, 0), z=THICKNESS / 2))
keyway = s3d.extrude("keyway", s3d.rect(KEYWAY_WIDTH, KEYWAY_LENGTH), KEYWAY_DEPTH)
s3d.cut(gear, s3d.at(keyway, z=(THICKNESS - KEYWAY_DEPTH) / 2))