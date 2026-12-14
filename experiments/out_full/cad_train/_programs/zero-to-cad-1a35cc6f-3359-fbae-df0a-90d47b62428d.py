import sand3d as s3d

LENGTH = 100.0
WIDTH = 60.0
HEIGHT = 15.0
INLET_DIAMETER = 12.0
OUTLET_DIAMETER = 8.0
OUTLET_SPACING_Y = 25.0
CHANNEL_WIDTH = 10.0
CHANNEL_HEIGHT = 6.0
VENT_HOLE_DIA = 4.0
VENT_COLS = 5
VENT_SPACING_X = 10.0
EDGE_CHAMFER = 1.0
LONG_CHANNEL_LENGTH = LENGTH / 2 - 5.0
outline = [(-LENGTH / 2 + EDGE_CHAMFER, -WIDTH / 2), (LENGTH / 2 - EDGE_CHAMFER, -WIDTH / 2), (LENGTH / 2, -WIDTH / 2 + EDGE_CHAMFER), (LENGTH / 2, WIDTH / 2 - EDGE_CHAMFER), (LENGTH / 2 - EDGE_CHAMFER, WIDTH / 2), (-LENGTH / 2 + EDGE_CHAMFER, WIDTH / 2), (-LENGTH / 2, WIDTH / 2 - EDGE_CHAMFER), (-LENGTH / 2, -WIDTH / 2 + EDGE_CHAMFER)]
base = s3d.extrude("Manifold", s3d.poly(outline), HEIGHT)
s3d.hole(base, INLET_DIAMETER)
outlets = [s3d.Frame((0, -OUTLET_SPACING_Y, HEIGHT / 2), normal=(1, 0, 0)), s3d.Frame((0, 0, HEIGHT / 2), normal=(1, 0, 0)), s3d.Frame((0, OUTLET_SPACING_Y, HEIGHT / 2), normal=(1, 0, 0))]
s3d.hole(base, OUTLET_DIAMETER, on=outlets)
central_channel = s3d.box("Central channel", INLET_DIAMETER, CHANNEL_HEIGHT, HEIGHT + 2)
long_channel = s3d.at(s3d.box("Long channel", LONG_CHANNEL_LENGTH, CHANNEL_WIDTH, HEIGHT + 2), x=-LONG_CHANNEL_LENGTH / 2)
s3d.cut(base, central_channel, long_channel)
s3d.hole(base, VENT_HOLE_DIA, on=s3d.grid(VENT_COLS, 1, VENT_SPACING_X, 0))