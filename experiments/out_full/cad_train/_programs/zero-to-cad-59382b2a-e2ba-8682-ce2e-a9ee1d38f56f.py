import sand3d as s3d
import math

PANEL_LENGTH = 80.0
PANEL_WIDTH = 60.0
PANEL_THICKNESS = 5.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 1.0
PENTAGON_SIDE = 5.0
ROWS = 3
COLS = 4
HORIZONTAL_SPACING = 20.0
VERTICAL_SPACING = 15.0

panel = s3d.extrude("Panel", s3d.rect(PANEL_LENGTH, PANEL_WIDTH, chamfer=CHAMFER_SIZE), PANEL_THICKNESS)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(PANEL_LENGTH - 2 * WALL_THICKNESS, PANEL_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), PANEL_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(panel, cavity)
pentagon = s3d.extrude("Pentagon cutter", s3d.polygon(5, PENTAGON_SIDE / (2 * math.sin(math.pi / 5))), PANEL_THICKNESS + 2 * WALL_THICKNESS)
pentagon_cuts = s3d.at(pentagon, on=s3d.grid(COLS, ROWS, HORIZONTAL_SPACING, VERTICAL_SPACING), z=-WALL_THICKNESS)
s3d.cut(panel, pentagon_cuts)