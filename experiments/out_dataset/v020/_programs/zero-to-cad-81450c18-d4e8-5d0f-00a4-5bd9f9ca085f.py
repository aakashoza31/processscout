import sand3d as s3d
BASE_RADIUS = 20.0
AMPLITUDE = 5.0
WALL_THICKNESS = 3.0
BELLOWS_LENGTH = 80.0
CONVOLUTION_COUNT = 5
RIB_HEIGHT = 2.0
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_LENGTH = 8.0
VENT_DEPTH = WALL_THICKNESS / 2.0
VENT_SLOT_COUNT = 8
# Five-wave-half-period sinusoidal wall samples, spaced evenly along the bellows.
outer_wall = [(20.0, 0), (21.55, 8), (22.94, 16), (24.05, 24), (24.76, 32), (27.0, 40), (24.76, 48), (24.05, 56), (22.94, 64), (21.55, 72), (20.0, 80)]
inner_wall = [(17.0, 0), (18.55, 8), (19.94, 16), (21.05, 24), (21.76, 32), (24.0, 40), (21.76, 48), (21.05, 56), (19.94, 64), (18.55, 72), (17.0, 80)]
bellows = s3d.revolve("Bellows", outer_wall + list(reversed(inner_wall)))
vent = s3d.box("Vent", VENT_DEPTH + WALL_THICKNESS, VENT_SLOT_LENGTH, VENT_SLOT_WIDTH)
vent = s3d.at(vent, x=BASE_RADIUS + AMPLITUDE - VENT_DEPTH / 2.0 - (VENT_DEPTH + WALL_THICKNESS) / 2.0, z=-VENT_SLOT_WIDTH / 2.0)
s3d.cut(bellows, s3d.at(vent, on=s3d.ring(VENT_SLOT_COUNT, 0)))