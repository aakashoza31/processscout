import sand3d as s3d
import math

PLATE_LENGTH = 100.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 8.0
BORDER_CHAMFER = 1.0
HEX_RADIUS = 3.5
HEX_SPACING = 12.0
HEX_ROWS = 4
HEX_CUT_DEPTH = PLATE_THICKNESS * 0.6
SLOT_WIDTH = 6.0
SLOT_DEPTH = 2.0
BRACKET_TAB_WIDTH = 15.0
BRACKET_TAB_LENGTH = 30.0
BRACKET_TAB_THICKNESS = 8.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_SPACING = 10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_SPACING = 10.0
OVERLAP = 0.2

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(base, BORDER_CHAMFER, angle=45)
hex_tool = s3d.extrude("hex cutter", s3d.polygon(6, 2 * HEX_RADIUS), HEX_CUT_DEPTH + PLATE_THICKNESS)
hex_tool = s3d.at(hex_tool, z=PLATE_THICKNESS - HEX_CUT_DEPTH, rz=30)
row_y = -PLATE_WIDTH / 2 + math.sqrt(2) / 2 * HEX_SPACING / 2
hex_frames = s3d.grid(8, 1, HEX_SPACING, on=s3d.Frame((-2.0, row_y, 0)))
hex_frames += s3d.grid(7, 1, HEX_SPACING, on=s3d.Frame((-2.0, row_y + HEX_SPACING * 0.866, 0)))
hex_frames += s3d.grid(8, 1, HEX_SPACING, on=s3d.Frame((-2.0, row_y + 2 * HEX_SPACING * 0.866, 0)))
hex_frames += s3d.grid(7, 1, HEX_SPACING, on=s3d.Frame((-2.0, row_y + 3 * HEX_SPACING * 0.866, 0)))
s3d.cut(base, s3d.at(hex_tool, on=hex_frames))
slot_tool = s3d.box("slot cutter", SLOT_WIDTH, PLATE_LENGTH, SLOT_DEPTH + PLATE_THICKNESS)
slot_tool = s3d.at(slot_tool, z=PLATE_THICKNESS - SLOT_DEPTH)
s3d.cut(base, slot_tool)
tab_x = -PLATE_LENGTH / 2 - BRACKET_TAB_THICKNESS / 2 + OVERLAP
tab = s3d.box("bracket tab", BRACKET_TAB_THICKNESS, BRACKET_TAB_WIDTH, BRACKET_TAB_LENGTH)
tab = s3d.at(tab, x=tab_x, z=PLATE_THICKNESS / 2 - BRACKET_TAB_LENGTH / 2)
s3d.chamfer(tab, BORDER_CHAMFER / 2, angle=45)
s3d.hole(tab, MOUNTING_HOLE_DIA, on=s3d.grid(1, 2, 0, MOUNTING_HOLE_SPACING, on=s3d.Frame((tab_x, 0, 0))))
s3d.join(base, tab)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(9, 3, RIB_SPACING, RIB_SPACING, on=s3d.Frame((0, 0, 0))))
s3d.join(base, ribs)