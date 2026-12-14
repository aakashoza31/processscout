import sand3d as s3d
import math

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 3.0
RIDGE_WIDTH = 20.0
RIDGE_HEIGHT = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
NUM_HOLES = 5
CHAMFER_SIZE = 0.2
HEX_SIDE = 4.0
HEX_ROWS = 6
HEX_COLS = 8
HEX_CUT_DEPTH = 2.0

base = s3d.box("result", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
ridge = s3d.at(s3d.box("ridge", RIDGE_WIDTH, PANEL_HEIGHT, RIDGE_HEIGHT), z=PANEL_THICKNESS)
s3d.join(base, ridge)
s3d.hole(base, RIDGE_WIDTH * 0.4, depth=RIDGE_HEIGHT, on=(0, 0, PANEL_THICKNESS + RIDGE_HEIGHT))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, NUM_HOLES, HOLE_SPACING).turn(rz=90).move(z=PANEL_THICKNESS + RIDGE_HEIGHT))
hex_profile = s3d.polygon(6, HEX_SIDE)
hex_frames = s3d.grid(HEX_COLS, HEX_ROWS, HEX_SIDE * 1.5, math.sqrt(3) * HEX_SIDE).move(z=0).turn(rz=30)
hex_tool = s3d.extrude("hex recess cutter", hex_profile, HEX_CUT_DEPTH)
s3d.cut(base, s3d.at(hex_tool, on=hex_frames))