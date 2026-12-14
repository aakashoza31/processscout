import sand3d as s3d

OUTER_RADIUS = 45
INNER_RADIUS = 30
THICKNESS = 6
SHELL_THICKNESS = 2
TAB_WIDTH = 12
TAB_HEIGHT = 12
NUM_SLITS = 12
SLIT_WIDTH = 3
SLIT_DEPTH = 8
MESH_HOLE_DIA = 2
MESH_SPACING = 5

plate = s3d.cylinder("vent", OUTER_RADIUS * 2, THICKNESS)
plate = s3d.join(plate, s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), THICKNESS))
plate = s3d.cut(plate, s3d.at(s3d.cylinder("cavity", (OUTER_RADIUS - SHELL_THICKNESS) * 2, THICKNESS), z=SHELL_THICKNESS))
plate = s3d.hole(plate, INNER_RADIUS * 2)
slit_tool = s3d.box("slit", SLIT_WIDTH, SLIT_DEPTH, THICKNESS + SHELL_THICKNESS)
slits = s3d.at(slit_tool, on=s3d.ring(NUM_SLITS, OUTER_RADIUS - SLIT_DEPTH / 2))
plate = s3d.cut(plate, slits)
count = int((2 * INNER_RADIUS) / MESH_SPACING)
plate = s3d.hole(plate, MESH_HOLE_DIA, on=s3d.grid(count, count, MESH_SPACING, MESH_SPACING))