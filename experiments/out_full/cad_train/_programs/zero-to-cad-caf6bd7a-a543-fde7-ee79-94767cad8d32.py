import sand3d as s3d

ARM_LENGTH = 80.0
OUTER_DIAMETER = 30.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 2.5
RIB_SPACING = 15.0
NUM_RIBS = 3
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLS = 2

shell = s3d.cylinder("tube", OUTER_DIAMETER, ARM_LENGTH)
cavity = s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, ARM_LENGTH - 2 * WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(shell, cavity)

rib = s3d.cylinder("rib", OUTER_DIAMETER + 2 * RIB_THICKNESS, RIB_THICKNESS)
rib_frames = [s3d.Frame((0, 0, 25)), s3d.Frame((0, 0, 40)), s3d.Frame((0, 0, 55))]
s3d.join(shell, s3d.at(rib, on=rib_frames))

hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, OUTER_DIAMETER / (HOLE_COLS + 1), OUTER_DIAMETER / (HOLE_ROWS + 1))
s3d.hole(shell, HOLE_DIAMETER, on=hole_frames)