import sand3d as s3d
import math

PULLEY_OUTER_DIAMETER = 80.0
PULLEY_WIDTH = 20.0
RIM_THICKNESS = 5.0
CORE_HONEYCOMB_CELL_RADIUS = 6.0
CORE_HONEYCOMB_WALL_THICKNESS = 1.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 5.0
RIM_CHAMFER = 1.0

outer_radius = PULLEY_OUTER_DIAMETER / 2
core_radius = outer_radius - RIM_THICKNESS - CORE_HONEYCOMB_WALL_THICKNESS
half_width = PULLEY_WIDTH / 2
chamfer_start_z = half_width - RIM_CHAMFER
top_radius = outer_radius - RIM_CHAMFER

body = s3d.revolve("PulleyBody", [(0, 0), (outer_radius, 0), (outer_radius, PULLEY_WIDTH - RIM_CHAMFER), (top_radius, PULLEY_WIDTH), (0, PULLEY_WIDTH)])
s3d.at(body, z=-half_width)

# Honeycomb cell openings, matching the source's small hexagonal cutter profile.
hex_radius = CORE_HONEYCOMB_CELL_RADIUS / 2
hexagon = s3d.polygon(6, hex_radius * 2)
hex_cutter = s3d.extrude("HoneycombCutter", hexagon, PULLEY_WIDTH)
hex_frames = []
cols = int((2 * core_radius) // (2 * CORE_HONEYCOMB_CELL_RADIUS * 0.75)) + 2
rows = int((2 * core_radius) // (math.sqrt(3) * CORE_HONEYCOMB_CELL_RADIUS)) + 2
for col in range(-cols, cols + 1):
    for row in range(-rows, rows + 1):
        x = col * (2 * CORE_HONEYCOMB_CELL_RADIUS * 0.75)
        y = row * (math.sqrt(3) * CORE_HONEYCOMB_CELL_RADIUS) + (col % 2) * (math.sqrt(3) * CORE_HONEYCOMB_CELL_RADIUS / 2)
        if x*x + y*y < core_radius*core_radius:
            hex_frames.append(s3d.Frame((x, y, 0)))
if hex_frames:
    s3d.cut(body, s3d.at(hex_cutter, on=hex_frames))

hole_radius_position = outer_radius - RIM_THICKNESS / 2
s3d.hole(body, HOLE_DIAMETER, depth=PULLEY_WIDTH, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=s3d.ring(6, hole_radius_position))
s3d.transform(body, z=half_width)
