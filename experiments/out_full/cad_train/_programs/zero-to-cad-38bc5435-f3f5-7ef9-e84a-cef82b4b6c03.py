import sand3d as s3d

OUTER_DIAMETER = 80.0
SHELL_THICKNESS = 4.0
HEIGHT = 30.0
SKIRT_HEIGHT = 6.0
SKIRT_THICKNESS = 5.0
PIN_HOLE_DIAMETER = 6.0
PIN_HOLE_DEPTH = 8.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_SPACING = 20.0
RIB_HEIGHT = HEIGHT - SKIRT_HEIGHT - 2.0

body = s3d.cylinder("body", OUTER_DIAMETER, HEIGHT)
s3d.hole(body, OUTER_DIAMETER - 2 * SHELL_THICKNESS, depth=HEIGHT - SKIRT_HEIGHT)
skirt = s3d.cylinder("skirt", OUTER_DIAMETER + 2 * SKIRT_THICKNESS, SKIRT_HEIGHT)
s3d.join(body, skirt)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
# The pin-hole position is already open within the shell cavity.
rib = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, x=OUTER_DIAMETER / 2 - SHELL_THICKNESS - RIB_THICKNESS / 2, z=SKIRT_HEIGHT + RIB_SPACING / 2)
s3d.join(body, rib)