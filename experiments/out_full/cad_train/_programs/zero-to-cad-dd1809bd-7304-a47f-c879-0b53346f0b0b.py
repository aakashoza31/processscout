import sand3d as s3d
import math

BRACKET_LENGTH = 60.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 10.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
HOLE_DIAMETER = 3.5
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = 10.0
HONEY_CELL_RADIUS = 4.0
HONEY_WALL_THICKNESS = 0.8
CHAMFER_DISTANCE = 0.8

part = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
slot = s3d.box("slot tool", SLOT_LENGTH, BRACKET_THICKNESS + 2 * CHAMFER_DISTANCE, SLOT_WIDTH)
slot = s3d.at(slot, y=BRACKET_WIDTH / 2 - BRACKET_THICKNESS / 2, z=(BRACKET_THICKNESS - SLOT_WIDTH) / 2)
s3d.cut(part, slot)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="all")
hex_radius = (HONEY_CELL_RADIUS - HONEY_WALL_THICKNESS / 2) / 2
hex_tool = s3d.extrude("hex tool", s3d.polygon(6, hex_radius * 2), BRACKET_THICKNESS)
# Alternate rows are offset by one quarter of the 24 mm column pitch.
row_pitch = HONEY_CELL_RADIUS * math.sqrt(3)
column_pitch = HONEY_CELL_RADIUS * 3
frames = (s3d.grid(3, 1, column_pitch, on=s3d.Frame((0, -2 * row_pitch, 0))) +
          s3d.grid(3, 1, column_pitch, on=s3d.Frame((0, 0, 0))) +
          s3d.grid(3, 1, column_pitch, on=s3d.Frame((0, 2 * row_pitch, 0))) +
          s3d.grid(3, 1, column_pitch, on=s3d.Frame((-6, -row_pitch, 0))) +
          s3d.grid(3, 1, column_pitch, on=s3d.Frame((-6, row_pitch, 0))))
s3d.cut(part, s3d.at(hex_tool, on=frames))