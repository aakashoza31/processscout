import sand3d as s3d

OUTER_RADIUS = 45
INNER_RADIUS = 30
HEIGHT = 20
RIB_AMPLITUDE = 2
RIB_FREQUENCY = 4
NUM_RIB_POINTS = 30
HOLE_DIAMETER = 5
COUNTERSINK_DIAMETER = 9
COUNTERSINK_DEPTH = 4
HOLE_POSITION_Z = 15
CHAMFER_SIZE = 0.5

lower_ribs = [(INNER_RADIUS, 0), (OUTER_RADIUS, 0), (47, 1.25), (45, 2.5), (43, 3.75), (45, 5), (47, 6.25), (45, 7.5), (43, 8.75), (45, 10)]
upper_ribs = [(47, 11.25), (45, 12.5), (43, 13.75), (45, 15), (47, 16.25), (45, 17.5), (43, 18.75), (43.5, 19.33), (44.5, 19.5), (30.5, 19.5), (INNER_RADIUS, HEIGHT)]
body = s3d.revolve("Bracket", lower_ribs + upper_ribs)