import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
LENGTH = 100.0
SPLINE_TOOTH_DEPTH = 5.0
NUM_SPLINE_TEETH = 8
SLOT_CLEARANCE = 1.0
HEX_SOCKET_HEAD_DIAMETER = 10.0
HEX_SOCKET_HEAD_HEIGHT = 5.0
HEX_SOCKET_SHANK_DIAMETER = 6.0
HEX_SOCKET_SHANK_LENGTH = 20.0
HEX_SOCKET_PITCH = 15.0
CHAMFER_DISTANCE = 1.0
WALL_THICKNESS = (OUTER_DIAMETER - INNER_DIAMETER) / 2
OUTER_RADIUS = OUTER_DIAMETER / 2
INNER_RADIUS = INNER_DIAMETER / 2
SLOT_DEPTH = WALL_THICKNESS - SLOT_CLEARANCE
SLOT_ANGLE = 360 / NUM_SPLINE_TEETH
SLOT_TANGENTIAL_WIDTH = 2 * INNER_RADIUS * math.sin(math.radians(SLOT_ANGLE / 2)) * 0.6
NUM_HEX_ROWS = int(LENGTH // HEX_SOCKET_PITCH)

housing = s3d.tube("Housing", OUTER_DIAMETER, INNER_DIAMETER, LENGTH)
slot_tool = s3d.extrude("Spline slot", s3d.rect(SLOT_DEPTH, SLOT_TANGENTIAL_WIDTH), LENGTH, both=True)
slot_frames = s3d.ring(NUM_SPLINE_TEETH, INNER_RADIUS - SLOT_DEPTH / 2)
slot_tools = s3d.at(slot_tool, on=slot_frames)
s3d.cut(housing, slot_tools)

hex_tool = s3d.extrude("Hex socket cutter", s3d.polygon(6, HEX_SOCKET_HEAD_DIAMETER), HEX_SOCKET_HEAD_HEIGHT)
hex_frames = [s3d.Frame((38, 0, -42.5)), s3d.Frame((-38, 0, -42.5)), s3d.Frame((38, 0, -27.5)), s3d.Frame((-38, 0, -27.5)), s3d.Frame((38, 0, -12.5)), s3d.Frame((-38, 0, -12.5)), s3d.Frame((38, 0, 2.5)), s3d.Frame((-38, 0, 2.5)), s3d.Frame((38, 0, 17.5)), s3d.Frame((-38, 0, 17.5)), s3d.Frame((38, 0, 32.5)), s3d.Frame((-38, 0, 32.5)), s3d.Frame((38, 0, 47.5)), s3d.Frame((-38, 0, 47.5))]
s3d.cut(housing, s3d.at(hex_tool, on=hex_frames))
shank_tool = s3d.cylinder("Socket shank cutter", HEX_SOCKET_SHANK_DIAMETER, HEX_SOCKET_SHANK_LENGTH)
shank_frames = [s3d.Frame((38, 0, -37.5)), s3d.Frame((-38, 0, -37.5)), s3d.Frame((38, 0, -22.5)), s3d.Frame((-38, 0, -22.5)), s3d.Frame((38, 0, -7.5)), s3d.Frame((-38, 0, -7.5)), s3d.Frame((38, 0, 7.5)), s3d.Frame((-38, 0, 7.5)), s3d.Frame((38, 0, 22.5)), s3d.Frame((-38, 0, 22.5)), s3d.Frame((38, 0, 37.5)), s3d.Frame((-38, 0, 37.5)), s3d.Frame((38, 0, 52.5)), s3d.Frame((-38, 0, 52.5))]
s3d.cut(housing, s3d.at(shank_tool, on=shank_frames))