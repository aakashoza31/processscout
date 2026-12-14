import sand3d as s3d
import math

OUTER_DIAMETER = 60.0
WALL_THICKNESS = 2.0
KNOB_LENGTH = 40.0
KEY_WIDTH = 12.0
KEY_HEIGHT = 8.0
KEY_DEPTH = 3.0
CHAMFER_SIZE = 0.8
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.0
KNURL_COUNT = 24

body = s3d.cylinder("knob", OUTER_DIAMETER, KNOB_LENGTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom", angle=30.0)
cavity = s3d.at(s3d.cylinder("cavity tool", OUTER_DIAMETER - 2 * WALL_THICKNESS, KNOB_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
key_tool = s3d.at(s3d.box("key tool", KEY_WIDTH, KEY_HEIGHT, KEY_DEPTH + WALL_THICKNESS), z=KNOB_LENGTH - KEY_DEPTH - WALL_THICKNESS)
s3d.cut(body, key_tool)
knurl_tool = s3d.cylinder("knurl tool", KNURL_WIDTH, KNURL_DEPTH)
knurl_tools = s3d.at(knurl_tool, on=s3d.ring(KNURL_COUNT, OUTER_DIAMETER / 2 + KNURL_WIDTH / 2 - 0.05), z=0)
s3d.cut(body, knurl_tools)