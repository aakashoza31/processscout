import sand3d as s3d

CONDUIT_LENGTH = 80.0
CONDUIT_WIDTH = 45.0
CONDUIT_HEIGHT = 30.0
WALL_THICKNESS = 2.5
TOP_FILLET_RADIUS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_SPACING = 15.0
INLET_DIA = 8.0
OUTLET_DIA = 8.0

outer = s3d.box("Conduit", CONDUIT_LENGTH, CONDUIT_WIDTH, CONDUIT_HEIGHT)
s3d.fillet(outer, TOP_FILLET_RADIUS, edges="top")
cavity = s3d.at(s3d.box("Cavity", CONDUIT_LENGTH - 2 * WALL_THICKNESS, CONDUIT_WIDTH - 2 * WALL_THICKNESS, CONDUIT_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(6, 1, RIB_SPACING), z=0)
s3d.join(outer, ribs)
s3d.hole(outer, INLET_DIA, depth=CONDUIT_LENGTH + 2 * WALL_THICKNESS, on=s3d.Frame((0, 0, CONDUIT_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))