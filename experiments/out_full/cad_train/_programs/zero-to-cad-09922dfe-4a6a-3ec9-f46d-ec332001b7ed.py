import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 10.0
WALL_THICKNESS = 2.0
CHAMFER_DIST = 0.5
FILLET_RADIUS_TOP = 0.2
HOLE_DIAMETER = 2.0
HOLE_DEPTH = 4.0
HOLE_SPACING = 15.0
LASER_ETCH_DEPTH = 0.5
LASER_PATTERN_SPACING = 10.0
LASER_SLOT_WIDTH = 2.0
LASER_SLOT_HEIGHT = 4.0

rail = s3d.extrude("rail", s3d.rect(RAIL_WIDTH, RAIL_HEIGHT, chamfer=CHAMFER_DIST), RAIL_LENGTH)
s3d.fillet(rail, FILLET_RADIUS_TOP, edges="top")
s3d.hole(rail, HOLE_DIAMETER, depth=HOLE_DEPTH, on=rail.face("top"))
s3d.pocket(rail, s3d.rect(LASER_SLOT_WIDTH, LASER_SLOT_HEIGHT), depth=LASER_ETCH_DEPTH, on=rail.face("top").move(x=-LASER_PATTERN_SPACING, y=0))
s3d.pocket(rail, s3d.rect(LASER_SLOT_WIDTH, LASER_SLOT_HEIGHT), depth=LASER_ETCH_DEPTH, on=rail.face("top"))
s3d.pocket(rail, s3d.rect(LASER_SLOT_WIDTH, LASER_SLOT_HEIGHT), depth=LASER_ETCH_DEPTH, on=rail.face("top").move(x=LASER_PATTERN_SPACING, y=0))