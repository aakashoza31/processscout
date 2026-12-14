import sand3d as s3d

OUTER_RADIUS = 40.0
WALL_THICKNESS = 4.0
HOUSING_LENGTH = 50.0
STEP_LENGTH = 20.0
INNER_ENTRANCE_RADIUS = 30.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 12.0
TAB_THICKNESS = 5.0
TAB_OFFSET = 35.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 15.0

TOTAL_LENGTH = HOUSING_LENGTH + STEP_LENGTH
CUTTER_EXTRA = WALL_THICKNESS * 2
HOLE_DEPTH = TOTAL_LENGTH + CUTTER_EXTRA

housing = s3d.cylinder("Housing", OUTER_RADIUS * 2, TOTAL_LENGTH)
s3d.fillet(housing, FILLET_RADIUS, edges="top")
cavity = s3d.at(s3d.cylinder("InnerCavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, TOTAL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
entrance = s3d.cylinder("Entrance", INNER_ENTRANCE_RADIUS * 2, STEP_LENGTH + CUTTER_EXTRA)
s3d.cut(housing, s3d.at(entrance, z=-WALL_THICKNESS))

tab = s3d.box("LockingTab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT)
tab = s3d.at(tab, x=OUTER_RADIUS, y=-TAB_THICKNESS / 2, z=TAB_OFFSET - TAB_HEIGHT / 2)
s3d.chamfer(tab, CHAMFER_DISTANCE)
s3d.join(housing, tab)

hole_x = OUTER_RADIUS - WALL_THICKNESS / 2
holes = s3d.cylinder("MountingHoleCutter", HOLE_DIAMETER, HOLE_DEPTH)
holes = s3d.at(holes, x=hole_x, y=TOTAL_LENGTH / 2 - HOLE_SPACING / 2 + HOLE_DEPTH / 2, z=0, rx=90)
holes2 = s3d.copy(holes)
holes2 = s3d.at(holes2, y=-HOLE_SPACING / 2 - TOTAL_LENGTH / 2 + HOLE_DEPTH / 2)
s3d.cut(housing, holes, holes2)
