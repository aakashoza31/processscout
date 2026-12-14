import sand3d as s3d

LENGTH = 80.0
WIDTH = 60.0
HEIGHT = 30.0
WALL_THICKNESS = 3.0
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 2.5
VENT_SLOT_WIDTH = 8.0
CHAMFER_DIST = 1.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 25.0

housing = s3d.box("Housing", LENGTH, WIDTH, HEIGHT)
s3d.chamfer(housing, CHAMFER_DIST, edges="side", angle=10.0)
cavity = s3d.at(s3d.box("Interior cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
pocket = s3d.at(s3d.box("Side pocket", POCKET_DEPTH + WALL_THICKNESS, POCKET_WIDTH, POCKET_HEIGHT), x=LENGTH / 2 - POCKET_DEPTH / 2 + WALL_THICKNESS / 2, y=-(LENGTH / 2 - WALL_THICKNESS - POCKET_WIDTH / 2), z=(HEIGHT - POCKET_HEIGHT) / 2)
s3d.cut(housing, pocket)
vent = s3d.at(s3d.box("Ventilation slot", LENGTH + 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS, VENT_SLOT_WIDTH), z=(HEIGHT - VENT_SLOT_WIDTH) / 2)
s3d.cut(housing, vent)
rib = s3d.at(s3d.box("Internal rib", RIB_HEIGHT, RIB_THICKNESS, RIB_HEIGHT), x=LENGTH / 2 - WALL_THICKNESS - RIB_HEIGHT / 2, z=(HEIGHT - RIB_HEIGHT) / 2)
s3d.join(housing, rib)
s3d.hole(housing, HOLE_DIAMETER, depth=HEIGHT + 2 * WALL_THICKNESS, on=s3d.grid(2, 1, HOLE_SPACING))