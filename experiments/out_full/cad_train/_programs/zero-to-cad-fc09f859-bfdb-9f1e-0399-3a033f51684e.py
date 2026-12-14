import sand3d as s3d
import math

BRACKET_SIZE = 80.0
BRACKET_THICKNESS = 10.0
SLOT_WIDTH = 12.0
SLOT_OFFSET = 15.0
SLOT_LENGTH = (BRACKET_SIZE - 2 * SLOT_OFFSET) * math.sqrt(2)

bracket = s3d.box("Bracket", BRACKET_SIZE, BRACKET_SIZE, BRACKET_THICKNESS)
slot = s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, BRACKET_THICKNESS), rz=45)
s3d.cut(bracket, slot)