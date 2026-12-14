import sand3d as s3d
import math

KNOB_DIAMETER = 60
KNOB_HEIGHT = 20
STEM_LENGTH = 30
STEM_RADIUS = 8
HEX_FLAT_TO_FLAT = 6
HEX_DEPTH = 4
CHAMFER_LEN = 1.5
WALL_THICKNESS = 2
SLOT_WIDTH = 4
SLOT_LENGTH = KNOB_DIAMETER - 2 * WALL_THICKNESS
GROOVE_DEPTH = WALL_THICKNESS / 2
HEX_RADIUS = HEX_FLAT_TO_FLAT / (2 * math.cos(math.radians(30)))
PAD_WIDTH = 10
PAD_LENGTH = 10
PAD_HEIGHT = 5
CUTTER_EXTRA = WALL_THICKNESS
EPSILON = WALL_THICKNESS / 1000

knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.pocket(knob, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=GROOVE_DEPTH, on=knob.face("top"))
stem = s3d.at(s3d.cylinder("Stem", 2 * STEM_RADIUS, STEM_LENGTH - CHAMFER_LEN), z=KNOB_HEIGHT)
chamfer = s3d.at(s3d.cone("Stem chamfer", 2 * STEM_RADIUS, CHAMFER_LEN, d2=2 * (STEM_RADIUS - CHAMFER_LEN)), z=KNOB_HEIGHT + STEM_LENGTH - CHAMFER_LEN)
s3d.join(knob, stem, chamfer)
socket = s3d.at(s3d.extrude("Hex socket cutter", s3d.polygon(6, HEX_FLAT_TO_FLAT / (2 * math.cos(math.radians(30)))), HEX_DEPTH + CUTTER_EXTRA), z=KNOB_HEIGHT + STEM_LENGTH - HEX_DEPTH - CUTTER_EXTRA / 2)
s3d.cut(knob, socket)
pad = s3d.at(s3d.box("Raised feature", PAD_WIDTH, PAD_LENGTH, PAD_HEIGHT + EPSILON), y=KNOB_DIAMETER / 4, z=KNOB_HEIGHT - EPSILON / 2)
s3d.join(knob, pad)