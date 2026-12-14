import sand3d as s3d
import math

INNER_RADIUS = 115.0
GRID_RADIUS = 118.0
CYLINDER_DEPTH = 300.0
GRID_BAR_WIDTH = 3.0
GRID_DEPTH = 3.0
GRID_PITCH = 25.0
GRID_COUNT = 12
DRAFT_DEPTH = 25.0
DRAFT_ANGLE = 3.0

body = s3d.cylinder("ParametricGridCylinder", 2 * INNER_RADIUS, CYLINDER_DEPTH)
s3d.transform(body, z=GRID_DEPTH)
bar_span = 2 * GRID_RADIUS
vertical = s3d.at(s3d.box("vertical grid bars", GRID_BAR_WIDTH, bar_span, GRID_DEPTH), on=s3d.grid(GRID_COUNT, 1, GRID_PITCH), z=-GRID_DEPTH)
horizontal = s3d.at(s3d.box("horizontal grid bars", bar_span, GRID_BAR_WIDTH, GRID_DEPTH), on=s3d.grid(1, GRID_COUNT, 0, GRID_PITCH), z=-GRID_DEPTH)
lattice = s3d.join(vertical[0], vertical[1:], horizontal)
clip = s3d.cylinder("grid clipping cylinder", 2 * GRID_RADIUS, GRID_DEPTH)
s3d.transform(clip, z=-GRID_DEPTH)
s3d.intersect(lattice, clip)
s3d.transform(lattice, z=2 * GRID_DEPTH)
s3d.join(body, lattice)
