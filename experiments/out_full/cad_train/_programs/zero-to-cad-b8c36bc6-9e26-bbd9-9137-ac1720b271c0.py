import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 3.0
TOTAL_HEIGHT = 70.0
NUM_WAVES = 5
WAVE_AMPLITUDE = 4.0
RIB_RADIUS = 2.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 5.0
END_FLANGE_EXTRA = 8.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 6.0
POCKET_HEIGHT = 20.0

FLANGE_RADIUS = OUTER_RADIUS + END_FLANGE_EXTRA
HOLE_RADIUS = MOUNT_HOLE_DIAMETER / 2

# The three section runs are the flanged base, the alternating outer corrugations, and the returning inner wall.
base_run = [(HOLE_RADIUS, 0), (FLANGE_RADIUS, 0), (FLANGE_RADIUS, WALL_THICKNESS), (OUTER_RADIUS, WALL_THICKNESS)]
outer_run = [(34, 7), (30, 14), (26, 21), (30, 28), (34, 35), (30, 42), (26, 49), (30, 56), (34, 63), (30, 67), (FLANGE_RADIUS, 67)]
end_run = [(FLANGE_RADIUS, TOTAL_HEIGHT), (HOLE_RADIUS, TOTAL_HEIGHT), (HOLE_RADIUS, 67), (27, 67), (27, 56), (23, 49), (27, 42), (31, 35), (27, 28), (23, 21), (27, 14), (27, 3)]
profile = base_run + outer_run + end_run
body = s3d.revolve("Bellows", profile)