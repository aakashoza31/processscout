import sand3d as s3d
DUCT_LENGTH = 80.0
DUCT_WIDTH = 30.0
DUCT_HEIGHT = 20.0
WALL_THICKNESS = 2.0
INLET_CHAMFER = 1.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_COUNT = 3
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
HOLE_COUNT = 5

duct = s3d.box("Duct", DUCT_LENGTH, DUCT_WIDTH, DUCT_HEIGHT)
# Hollow along the duct, leaving closed ends as in the source's enclosed subtraction.
cavity = s3d.box("Cavity", DUCT_LENGTH - 2 * WALL_THICKNESS, DUCT_WIDTH - 2 * WALL_THICKNESS, DUCT_HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, x=WALL_THICKNESS, y=WALL_THICKNESS, z=WALL_THICKNESS)
duct = s3d.cut(duct, cavity)
# The ribs are centered across the cavity, positioned at the three source heights.
ribs = s3d.box("Rib", DUCT_LENGTH - 2 * WALL_THICKNESS, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(ribs, z=WALL_THICKNESS + (DUCT_HEIGHT - 2 * WALL_THICKNESS) / (RIB_COUNT + 1) - RIB_HEIGHT / 2 + RIB_HEIGHT / 2)
rib2 = s3d.at(s3d.copy(ribs), z=WALL_THICKNESS + 2 * (DUCT_HEIGHT - 2 * WALL_THICKNESS) / (RIB_COUNT + 1))
rib3 = s3d.at(s3d.copy(ribs), z=WALL_THICKNESS + 3 * (DUCT_HEIGHT - 2 * WALL_THICKNESS) / (RIB_COUNT + 1))
duct = s3d.join(duct, ribs, rib2, rib3)
# Five aligned holes through the top and bottom walls, on a grid along X.
s3d.hole(duct, HOLE_DIAMETER, depth=DUCT_HEIGHT + 2 * WALL_THICKNESS, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
# Bevel the four perimeter edges at the inlet end.
s3d.chamfer(duct, INLET_CHAMFER, edges="side", angle=45)