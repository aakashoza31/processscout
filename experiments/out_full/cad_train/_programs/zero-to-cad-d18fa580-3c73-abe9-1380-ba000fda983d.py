import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
OUTER_DEPTH = 20.0
WALL_THICKNESS = 4.0
CAVITY_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
CAVITY_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
CAVITY_DEPTH = OUTER_DEPTH - WALL_THICKNESS
POCKET_WIDTH = CAVITY_WIDTH * 0.6
POCKET_HEIGHT = CAVITY_HEIGHT * 0.3
POCKET_DEPTH = WALL_THICKNESS * 0.8
INLET_RADIUS = 8.0
INLET_DEPTH = OUTER_DEPTH - WALL_THICKNESS
CHAMFER_DISTANCE = 1.5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING_X = OUTER_WIDTH / 2 - 10.0
MOUNT_HOLE_SPACING_Y = OUTER_HEIGHT / 2 - 10.0
MOUNT_ROWS = 2
MOUNT_COLS = 2
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_LENGTH = 8.0
RIB_SPACING = 15.0
CUTTER_EXTRA = WALL_THICKNESS
RIB_JOIN_OVERLAP = 0.01

housing = s3d.box("Housing", OUTER_WIDTH, OUTER_HEIGHT, OUTER_DEPTH)
cavity = s3d.box("Cavity cutter", CAVITY_WIDTH, CAVITY_HEIGHT, CAVITY_DEPTH)
s3d.cut(housing, cavity)
s3d.hole(housing, MOUNT_HOLE_DIA, on=s3d.grid(MOUNT_COLS, MOUNT_ROWS, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
front = housing.face("+Y")
pocket = s3d.extrude("Pocket tool", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), POCKET_DEPTH + CUTTER_EXTRA)
pocket = s3d.at(pocket, on=front, rx=180)
s3d.cut(housing, pocket)
inlet = s3d.cylinder("Inlet tool", 2 * INLET_RADIUS, INLET_DEPTH + CUTTER_EXTRA)
inlet = s3d.at(inlet, on=front, rx=180)
s3d.cut(housing, inlet)
rib = s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_LENGTH)
rib = s3d.at(rib, z=OUTER_DEPTH - RIB_JOIN_OVERLAP)
upper_ribs = s3d.at(s3d.copy(rib), on=s3d.grid(3, 1, RIB_SPACING).move(y=RIB_SPACING))
lower_ribs = s3d.at(s3d.copy(rib), on=s3d.grid(3, 1, RIB_SPACING).move(y=-RIB_SPACING))
side_ribs = s3d.at(rib, on=s3d.grid(1, 2, 0, RIB_SPACING))
s3d.join(housing, upper_ribs, lower_ribs, side_ribs)
s3d.chamfer(housing, CHAMFER_DISTANCE, edges="side")