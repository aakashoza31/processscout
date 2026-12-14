import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
THICKNESS = 8.0
FRAME_THICKNESS = 4.0
CENTRAL_HOLE_DIAMETER = 30.0
CORNER_FILLET_RADIUS = 3.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 6.0
RIB_LENGTH = 20.0

base = s3d.box("base", OUTER_WIDTH, OUTER_DEPTH, THICKNESS)
s3d.fillet(base, CORNER_FILLET_RADIUS, edges="top")
opening = s3d.at(s3d.box("opening", OUTER_WIDTH - 2 * FRAME_THICKNESS, OUTER_DEPTH - 2 * FRAME_THICKNESS, THICKNESS + THICKNESS / 2), z=-(THICKNESS / 4))
s3d.cut(base, opening)
rib_x_offset = OUTER_WIDTH / 2 - FRAME_THICKNESS - RIB_WIDTH / 2
rib_y_offset = OUTER_DEPTH / 2 - FRAME_THICKNESS - RIB_WIDTH / 2
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=rib_x_offset)
ribs = s3d.join(base, ribs)
ribs = s3d.join(ribs, s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=-rib_x_offset))
ribs = s3d.join(ribs, s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=rib_y_offset))
ribs = s3d.join(ribs, s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=-rib_y_offset))