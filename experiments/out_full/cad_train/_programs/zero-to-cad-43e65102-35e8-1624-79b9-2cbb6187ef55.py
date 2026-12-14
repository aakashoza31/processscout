import sand3d as s3d

OUTER_RADIUS = 25.0
LENGTH = 80.0
SHELL_THICKNESS = 1.0
FILLET_RADIUS = 5.0
HOLE_DIAMETER = 4.0
NUM_ROWS = 4
NUM_COLUMNS = 4
EDGE_MARGIN = 5.0

part = s3d.cylinder("Shell", OUTER_RADIUS * 2, LENGTH)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")
cavity = s3d.cylinder("cavity", (OUTER_RADIUS - SHELL_THICKNESS) * 2, LENGTH - 2 * SHELL_THICKNESS)
s3d.fillet(cavity, FILLET_RADIUS - SHELL_THICKNESS, edges="top bottom")
s3d.cut(part, s3d.at(cavity, z=SHELL_THICKNESS))
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(NUM_ROWS, NUM_COLUMNS, (LENGTH - 2 * EDGE_MARGIN) / (NUM_ROWS - 1), (LENGTH - 2 * EDGE_MARGIN) / (NUM_COLUMNS - 1)).move(z=LENGTH - SHELL_THICKNESS - HOLE_DIAMETER / 2))