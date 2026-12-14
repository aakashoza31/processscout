import sand3d as s3d

BELLOWS_LENGTH = 80.0
NUM_WAVES = 6
WAVE_AMPLITUDE = 10.0
BASE_RADIUS = 15.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
RIB_DEPTH = 4.0
RIB_HEIGHT = 12.0
RIB_WIDTH = 10.0

# Stations sample the source's single half-sine exterior and its inward wall offset.
outer_stations = [(15.0, 0.5), (18.83, 10.0), (22.07, 20.0), (24.24, 30.0), (25.0, 40.0), (24.24, 50.0), (22.07, 60.0), (18.83, 70.0), (15.0, 79.5)]
inner_stations = [(11.78, 77.0), (15.62, 70.0), (18.86, 60.0), (21.06, 50.0), (22.0, 40.0), (21.06, 30.0), (18.86, 20.0), (15.62, 10.0), (11.78, 3.0)]
outer = s3d.spline(outer_stations)
inner = s3d.spline(inner_stations)
profile = s3d.poly([(HOLE_DIAMETER / 2.0, 0.0), (BASE_RADIUS - CHAMFER_DISTANCE, 0.0), (BASE_RADIUS, CHAMFER_DISTANCE), outer, (BASE_RADIUS, BELLOWS_LENGTH - CHAMFER_DISTANCE), (BASE_RADIUS - CHAMFER_DISTANCE, BELLOWS_LENGTH), (HOLE_DIAMETER / 2.0, BELLOWS_LENGTH), (HOLE_DIAMETER / 2.0, BELLOWS_LENGTH - WALL_THICKNESS), inner, (HOLE_DIAMETER / 2.0, WALL_THICKNESS)])
bellows = s3d.revolve("Bellows", profile)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=BASE_RADIUS + WALL_THICKNESS / 2.0 + RIB_DEPTH / 2.0, z=BELLOWS_LENGTH / 2.0)
s3d.join(bellows, rib)