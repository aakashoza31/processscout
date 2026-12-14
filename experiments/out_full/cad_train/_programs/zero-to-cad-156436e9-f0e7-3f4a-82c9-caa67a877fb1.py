import sand3d as s3d
import math

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_THICKNESS = 12.0
WALL_THICKNESS = 2.0
CHAMFER_DISTANCE = 1.0
PENTAGON_SIDE = 5.0
GRID_ROWS = 3
GRID_COLS = 4
RIB_MARGIN = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0

pentagon_diameter = PENTAGON_SIDE / math.sin(math.pi / 5)
inner_width = FRAME_WIDTH - 2 * WALL_THICKNESS
inner_height = FRAME_HEIGHT - 2 * WALL_THICKNESS
rib_width = inner_width - 2 * RIB_MARGIN
x_spacing = inner_width / (GRID_COLS + 1)
y_spacing = inner_height / (GRID_ROWS + 1)
cavity_height = FRAME_THICKNESS - 2 * WALL_THICKNESS

frame = s3d.box("Frame", FRAME_WIDTH, FRAME_HEIGHT, FRAME_THICKNESS)
s3d.chamfer(frame, CHAMFER_DISTANCE, edges="all")
cavity = s3d.at(s3d.box("Enclosed cavity", inner_width, inner_height, cavity_height), z=WALL_THICKNESS)
s3d.cut(frame, cavity)
rib_top = FRAME_THICKNESS / 2 - WALL_THICKNESS / 2
rib = s3d.at(s3d.box("Internal rib", rib_width, RIB_THICKNESS, RIB_HEIGHT), z=rib_top - RIB_HEIGHT)
s3d.join(frame, rib)
openings = s3d.grid(GRID_COLS, GRID_ROWS, x_spacing, y_spacing).move(x=-inner_width / 2, y=-inner_height / 2)
s3d.hole(frame, pentagon_diameter, on=openings)