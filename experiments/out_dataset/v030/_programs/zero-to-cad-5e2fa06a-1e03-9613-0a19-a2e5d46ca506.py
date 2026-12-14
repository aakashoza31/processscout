import sand3d as s3d
OUTER_RADIUS = 40.0
WALL_THICKNESS = 2.0
CONDUIT_LENGTH = 80.0
COUNTERSINK_ANGLE = 82.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DEPTH = 3.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
RIB_COUNT = 4
HOLE_COUNT = 4
HOLE_AXIAL_OFFSET = 30.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
shell = s3d.cylinder("Conduit", OUTER_RADIUS * 2, CONDUIT_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", INNER_RADIUS * 2, CONDUIT_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(shell, cavity)
ribs = [s3d.at(s3d.box("rib", RIB_WIDTH, RIB_SPACING, RIB_HEIGHT), y=y, z=0) for y in (-78.0, -58.0, -38.0, -18.0)]
s3d.join(shell, ribs)
frames = s3d.ring(HOLE_COUNT, OUTER_RADIUS - WALL_THICKNESS / 2)
s3d.hole(shell, HOLE_DIAMETER, on=frames)
s3d.hole(shell, HOLE_DIAMETER, cbore=(COUNTERSINK_DEPTH, COUNTERSINK_ANGLE), on=frames.move(z=CONDUIT_LENGTH))
s3d.chamfer(shell, CHAMFER_DISTANCE, angle=30)
s3d.transform(shell, y=24.0, z=2.0)