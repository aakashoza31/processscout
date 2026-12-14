import sand3d as s3d

BRACKET_LENGTH = 90.0
BRACKET_WIDTH = 60.0
BRACKET_THICKNESS = 12.0
WALL_THICKNESS = 5.0
OPENING_WIDTH = 30.0
OPENING_HEIGHT = 40.0
TAP_HOLE_DIAMETER = 5.0
TAP_HOLE_DEPTH = BRACKET_THICKNESS - 2.0
CHAMFER_DISTANCE = 2.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 8.0
RIB_SPACING = 15.0
RIB_DEPTH = 4.0

plate = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, chamfer=CHAMFER_DISTANCE), BRACKET_THICKNESS)
s3d.pocket(plate, s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), depth=BRACKET_THICKNESS, on=plate.face("top"))
rib_frames = [s3d.Frame((0, -17.5, BRACKET_THICKNESS)), s3d.Frame((0, -2.5, BRACKET_THICKNESS)), s3d.Frame((0, 12.5, BRACKET_THICKNESS))]
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=rib_frames)
hole_frames = [plate.face("bottom").move(x=17.5, y=22.5), plate.face("bottom").move(x=-17.5, y=22.5), plate.face("bottom").move(x=-17.5, y=-22.5), plate.face("bottom").move(x=17.5, y=-22.5)]
s3d.hole(plate, TAP_HOLE_DIAMETER, depth=TAP_HOLE_DEPTH, on=hole_frames)
