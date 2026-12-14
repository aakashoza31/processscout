import sand3d as s3d
BASE_RADIUS = 20.0
TOP_RADIUS = 40.0
WALL_THICKNESS = 5.0
BELLOWS_AMPLITUDE = 4.0
BELLOWS_WAVES = 6
LENGTH = 80.0
GROOVE_Z = 30.0
GROOVE_RADIUS = BASE_RADIUS + WALL_THICKNESS / 2.0
RELIEF_Z = 55.0
RELIEF_WIDTH = WALL_THICKNESS - 1.0
RELIEF_HEIGHT = 8.0
RELIEF_DEPTH = WALL_THICKNESS / 2.0
CHAMFER_SIZE = 0.8

# These named radial profile runs mark wave starts, raised midpoints and ends at equal
# sixth-length intervals; the return run is offset inward by the wall thickness.
outer_lower = [(25, 0), (30.67, 6.67), (28.33, 13.33), (33, 20), (31.67, 26.67), (36.33, 33.33), (35, 40), (39.67, 46.67)]
outer_upper = [(38.33, 53.33), (43, 60), (41.67, 66.67), (47.33, 73.33), (44.2, 79.2)]
inner_upper = [(40.8, 79.2), (42.33, 73.33), (36.67, 66.67), (38, 60), (33.33, 53.33), (35, 46.67), (30, 40), (31.67, 33.33)]
inner_lower = [(26.67, 26.67), (28.33, 20), (23.33, 13.33), (25.67, 6.67), (25, 0)]
profile = s3d.poly(outer_lower + outer_upper + inner_upper + inner_lower)
bellows = s3d.revolve("Bellows", profile)