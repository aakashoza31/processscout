import sand3d as s3d
import math
COVER_LENGTH = 80
COVER_WIDTH = 60
COVER_THICKNESS = 5
CELL_OUTER_SIZE = 8
WALL_THICKNESS = 0.5
CELL_INNER_SIZE = CELL_OUTER_SIZE - 2 * WALL_THICKNESS
RIB_HEIGHT = COVER_THICKNESS - WALL_THICKNESS
COUNTERSINK_DIAMETER = 5
COUNTERSINK_HEAD_DIA = 8
EDGE_CHAMFER = 0.3

cover = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, chamfer=EDGE_CHAMFER), COVER_THICKNESS)
cols = int(COVER_LENGTH / (CELL_OUTER_SIZE * 1.5)) + 2
rows = int(COVER_WIDTH / (CELL_OUTER_SIZE * 0.866)) + 2
pitch_x = CELL_OUTER_SIZE * 1.5
pitch_y = CELL_OUTER_SIZE * 0.866
hex_tool = s3d.at(s3d.extrude("Hex cutter", s3d.polygon(6, CELL_INNER_SIZE), COVER_THICKNESS), z=-WALL_THICKNESS)
even_cells = s3d.at(s3d.copy(hex_tool), on=s3d.grid(cols + 1, rows * 2 + 1, pitch_x * 2, pitch_y))
odd_cells = s3d.at(hex_tool, on=s3d.grid(cols, rows * 2 + 1, pitch_x * 2, pitch_y).move(y=pitch_y / 2))
cover = s3d.cut(cover, even_cells, odd_cells)
s3d.hole(cover, COUNTERSINK_DIAMETER, csk=(COUNTERSINK_HEAD_DIA, 82))