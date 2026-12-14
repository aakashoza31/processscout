import sand3d as s3d

LEG_WIDTH = 20.0
LEG_LENGTH_LONG = 80.0
LEG_LENGTH_SHORT = 40.0
THICKNESS = 8.0
FILLET_RADIUS = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
RIB_SPACING = 12.0
RIB_OFFSET = 6.0
NUM_RIBS_LONG = 5
NUM_RIBS_SHORT = 3
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 20.0

outline = [(-20, -40), (20, -40), (20, 40), (0, 40), (0, 0), (-20, 0)]
base = s3d.extrude("BracketBase", s3d.poly(outline, fillet=FILLET_RADIUS), THICKNESS)
long_ribs = s3d.at(s3d.box("LongRib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, NUM_RIBS_LONG, 0, RIB_SPACING).move(x=12, y=-10), z=4)
short_ribs = s3d.at(s3d.box("ShortRib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, NUM_RIBS_SHORT, 0, RIB_SPACING).move(x=-12, y=-22), z=4)
s3d.join(base, long_ribs, short_ribs)