import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 70.0
BRACKET_THICKNESS = 6.0
NOTCH_RADIUS = 15.0
FILLET_RADIUS = 1.5
HOLE_CLEARANCE = 6.5
HOLE_SPACING = 20.0
HOLE_EDGE_OFFSET = 10.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 2.0
RIB_SPACING = 25.0

plate = s3d.at(s3d.box("Bracket", BRACKET_WIDTH, BRACKET_THICKNESS, BRACKET_HEIGHT), z=0)
hole_frames = [s3d.Frame((-BRACKET_WIDTH / 2 + HOLE_EDGE_OFFSET, 0, z), normal=(0, 1, 0)) for z in (15, 35, 55)]
s3d.hole(plate, HOLE_CLEARANCE, on=hole_frames)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), RIB_THICKNESS), on=s3d.grid(2, 1, RIB_SPACING).move(x=-5), y=BRACKET_THICKNESS / 2, z=35)
s3d.join(plate, ribs)