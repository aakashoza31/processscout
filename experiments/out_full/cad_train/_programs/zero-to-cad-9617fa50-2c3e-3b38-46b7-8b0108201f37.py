import sand3d as s3d

RAIL_LENGTH = 100
RAIL_WIDTH = 30
RAIL_HEIGHT = 12
WALL_THICKNESS = 2
CAVITY_WIDTH = RAIL_WIDTH - 2 * WALL_THICKNESS
CAVITY_HEIGHT = RAIL_HEIGHT - WALL_THICKNESS
RIB_THICKNESS = 1.5
RIB_HEIGHT = CAVITY_HEIGHT - 2
RIB_SPACING = 4
VENT_RADIUS = 3
FILLET_RADIUS = 0.8
N_RIBS = 3

rail = s3d.box("Rail", RAIL_WIDTH, RAIL_HEIGHT, RAIL_LENGTH)
s3d.fillet(rail, FILLET_RADIUS, edges="bottom")
cavity = s3d.at(s3d.box("Cavity", CAVITY_WIDTH, CAVITY_HEIGHT, RAIL_LENGTH + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(rail, cavity)
rib = s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RAIL_LENGTH)
ribs = s3d.at(rib, on=[s3d.Frame((0, -8.25, 0)), s3d.Frame((0, -2.75, 0)), s3d.Frame((0, 2.75, 0))])
s3d.join(rail, ribs)
s3d.hole(rail, 2 * VENT_RADIUS, depth=RAIL_LENGTH)
