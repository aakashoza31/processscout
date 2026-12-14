import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 100.0
PLATE_THICKNESS = 5.0
FLANGE_RADIUS = 30.0
FLANGE_HEIGHT = 6.0
HOLE_DIAMETER = 6.0
PATTERN_HOLE_COUNT = 12
PATTERN_RADIUS = 20.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
RIB_THICKNESS = 2.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_DEPTH = 2.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS), z=RIB_HEIGHT)
flange = s3d.at(s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_HEIGHT), z=RIB_HEIGHT + PLATE_THICKNESS)
s3d.join(plate, flange)
rib_frames = s3d.grid(3, 5, RIB_SPACING, RIB_SPACING).move(x=-10.0, y=-5.0)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=rib_frames)
s3d.join(plate, ribs)
underside = s3d.Frame((0, 0, RIB_HEIGHT), normal=(0, 0, -1))
s3d.hole(plate, HOLE_DIAMETER, depth=12.5, on=s3d.ring(PATTERN_HOLE_COUNT, PATTERN_RADIUS, on=underside))
corner_frames = s3d.grid(2, 2, PLATE_WIDTH - 20.0, PLATE_LENGTH - 20.0).move(z=RIB_HEIGHT)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS, on=corner_frames)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS, csk=(COUNTERSINK_DIAMETER, 90), on=corner_frames)