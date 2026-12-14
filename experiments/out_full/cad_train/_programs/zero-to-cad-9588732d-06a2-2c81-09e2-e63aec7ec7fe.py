import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
SHELL_THICKNESS = 2.0
HEX_SIDE = 5.0
HEX_ROWS = 4
HEX_COLS = 5
HEX_SPACING_X = HEX_SIDE * 1.5
HEX_SPACING_Y = HEX_SIDE * (3**0.5)
DRAFT_ANGLE = 0.005
HEX_DEPTH = BLOCK_HEIGHT + 2 * SHELL_THICKNESS + 2.0

body = s3d.box("shelled block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.fillet(body, SHELL_THICKNESS, edges="all")
cavity = s3d.box("internal cavity", BLOCK_LENGTH - 2 * SHELL_THICKNESS, BLOCK_WIDTH - 2 * SHELL_THICKNESS, BLOCK_HEIGHT - 2 * SHELL_THICKNESS)
cavity = s3d.at(cavity, z=SHELL_THICKNESS)
s3d.fillet(cavity, SHELL_THICKNESS / 2, edges="all")
s3d.cut(body, cavity)

wall = s3d.Frame((0, BLOCK_WIDTH / 2 + SHELL_THICKNESS, BLOCK_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
cutters = s3d.extrude("hexagonal cutter", s3d.polygon(6, HEX_SIDE), HEX_DEPTH, taper=DRAFT_ANGLE)
cutters = s3d.at(cutters, rx=180, on=wall)
s3d.cut(body, s3d.at(cutters, on=s3d.grid(HEX_COLS, HEX_ROWS, HEX_SPACING_X, HEX_SPACING_Y, on=wall)))