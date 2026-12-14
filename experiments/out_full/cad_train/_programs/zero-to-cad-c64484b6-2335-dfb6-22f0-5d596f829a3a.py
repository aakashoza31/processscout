import sand3d as s3d
import math
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 12.0
ROD_HOLE_DIAMETER = 8.0
CHAMFER_DISTANCE = 2.0
CELL_RADIUS = 3.0
CELL_SPACING_X = CELL_RADIUS * math.sqrt(3)
CELL_SPACING_Y = CELL_RADIUS * 1.5
WALL_MARGIN = 2.0
OVERLAP = 0.5
NX = int(ARM_WIDTH / CELL_SPACING_X) + 3
NY = int(ARM_THICKNESS / CELL_SPACING_Y) + 3
CUTTER_EXTRA = CHAMFER_DISTANCE
TAB_WIDTH = WALL_MARGIN
TAB_THICKNESS = ARM_THICKNESS / 2
TAB_X_OFFSET = ARM_WIDTH / 2 + WALL_MARGIN / 2 - OVERLAP

base = s3d.box("Part", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH)
s3d.chamfer(base, CHAMFER_DISTANCE)
s3d.hole(base, ROD_HOLE_DIAMETER)
cell_tool = s3d.extrude("hex cell cutter", s3d.polygon(6, CELL_RADIUS), ARM_LENGTH + 2 * CUTTER_EXTRA)
cells = s3d.at(cell_tool, on=s3d.grid(NX, NY, CELL_SPACING_X, CELL_SPACING_Y))
s3d.cut(base, cells)
tab = s3d.box("tab", TAB_WIDTH, TAB_THICKNESS, ARM_LENGTH)
tab = s3d.at(tab, x=TAB_X_OFFSET, z=-ARM_LENGTH / 2)
tab_mirror = s3d.transform(s3d.copy(tab), mirror="x")
s3d.join(base, tab, tab_mirror)