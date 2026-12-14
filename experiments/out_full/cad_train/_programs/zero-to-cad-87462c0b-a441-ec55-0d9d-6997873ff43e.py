import sand3d as s3d
OUTER_WIDTH = 80
OUTER_HEIGHT = 60
DEPTH = 30
WALL_THICKNESS = 4
INLET_RADIUS = 10
POCKET_WIDTH = 40
POCKET_HEIGHT = 30
POCKET_DEPTH = 6
FILLET_RADIUS_SMALL = 1
MOUNT_HOLE_DIAMETER = 5
MOUNT_SPACING = 30
CLEARANCE = WALL_THICKNESS / 2
POCKET_CUTTER_DEPTH = POCKET_DEPTH + CLEARANCE
HOLE_CUTTER_DEPTH = WALL_THICKNESS + CLEARANCE
housing = s3d.box("ExhaustValveHousing", OUTER_WIDTH, OUTER_HEIGHT, DEPTH)
interior = s3d.box("InteriorCutter", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, DEPTH + CLEARANCE)
interior = s3d.at(interior, z=DEPTH / 2 - (DEPTH + CLEARANCE) / 2)
housing = s3d.cut(housing, interior)
inlet = s3d.cylinder("InletCutter", INLET_RADIUS * 2, DEPTH + CLEARANCE)
inlet = s3d.at(inlet, x=OUTER_WIDTH / 2 - WALL_THICKNESS / 2, z=DEPTH / 2 - (DEPTH + CLEARANCE) / 2)
housing = s3d.cut(housing, inlet)
pocket = s3d.box("PocketCutter", POCKET_WIDTH, POCKET_CUTTER_DEPTH, POCKET_HEIGHT)
pocket = s3d.at(pocket, y=OUTER_HEIGHT / 2 - POCKET_CUTTER_DEPTH / 2, z=DEPTH / 2 - POCKET_HEIGHT / 2)
housing = s3d.cut(housing, pocket)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, depth=HOLE_CUTTER_DEPTH, on=s3d.grid(2, 1, MOUNT_SPACING).move(y=-OUTER_HEIGHT / 2))
s3d.fillet(housing, FILLET_RADIUS_SMALL, edges="side")