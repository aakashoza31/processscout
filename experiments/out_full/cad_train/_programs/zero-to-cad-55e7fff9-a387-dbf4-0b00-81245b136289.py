import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_HEIGHT = 20.0
RAIL_THICKNESS = 10.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 3.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_EDGE_OFFSET = 10.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 4.0

rail = s3d.extrude("Rail", s3d.rect(RAIL_THICKNESS, RAIL_HEIGHT, chamfer=CHAMFER_SIZE), RAIL_LENGTH)
s3d.pocket(rail, s3d.rect(KEYWAY_WIDTH, KEYWAY_DEPTH), depth=KEYWAY_DEPTH, on=rail.face("top"))
s3d.hole(rail, HOLE_DIAMETER, on=s3d.grid(1, 5, 0, HOLE_SPACING).move(y=-RAIL_LENGTH / 2 + HOLE_EDGE_OFFSET))
rib_offset = RAIL_THICKNESS / 2 - RIB_WIDTH / 2
right_rib = s3d.at(s3d.box("RightRib", RIB_WIDTH, RAIL_LENGTH, RIB_HEIGHT), x=rib_offset)
left_rib = s3d.at(s3d.box("LeftRib", RIB_WIDTH, RAIL_LENGTH, RIB_HEIGHT), x=-rib_offset)
s3d.join(rail, right_rib, left_rib)