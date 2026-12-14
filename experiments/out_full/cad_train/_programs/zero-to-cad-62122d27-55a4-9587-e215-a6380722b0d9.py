import sand3d as s3d
import math

COVER_LENGTH = 80
COVER_WIDTH = 60
INITIAL_THICKNESS = 3
SHELL_THICKNESS = 1
EDGE_CHAMFER = 0.5
CELL_RADIUS = 5
CELL_SPACING = CELL_RADIUS * 1.5
MARGIN = CELL_RADIUS * 2
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_OFFSET = 10

plate = s3d.box("Cover", COVER_LENGTH, COVER_WIDTH, INITIAL_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER)
cavity = s3d.at(s3d.box("closed cavity", COVER_LENGTH - 2 * SHELL_THICKNESS, COVER_WIDTH - 2 * SHELL_THICKNESS, INITIAL_THICKNESS - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(plate, cavity)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, COVER_LENGTH - 2 * MOUNT_HOLE_OFFSET, COVER_WIDTH - 2 * MOUNT_HOLE_OFFSET))
hex_tool = s3d.extrude("hex cutter", s3d.polygon(6, CELL_RADIUS / 2), INITIAL_THICKNESS + 2 * SHELL_THICKNESS)
hex_tool = s3d.at(hex_tool, z=-SHELL_THICKNESS)
cell_frames = s3d.grid(3, 4, CELL_SPACING * 1.5, CELL_SPACING * math.sqrt(3) / 2, stagger=True).move(x=-COVER_LENGTH / 2 + MARGIN, y=-COVER_WIDTH / 2 + MARGIN)
s3d.cut(plate, s3d.at(hex_tool, on=cell_frames))