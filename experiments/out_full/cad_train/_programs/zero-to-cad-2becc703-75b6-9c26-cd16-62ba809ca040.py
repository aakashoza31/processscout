import sand3d as s3d

LID_DIAMETER = 80.0
LID_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 2.0
RIB_POSITION = 12.0
VENT_SLOT_WIDTH = 12.0
VENT_SLOT_HEIGHT = 6.0
VENT_SLOT_DEPTH = WALL_THICKNESS + 1.0
CHAMFER_SIZE = 1.0

outer_radius = LID_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
chamfer_outer_radius = outer_radius - CHAMFER_SIZE
chamfer_inner_radius = inner_radius + CHAMFER_SIZE
chamfer_start_height = LID_HEIGHT - CHAMFER_SIZE
profile = [(inner_radius, 0), (outer_radius, 0), (outer_radius, chamfer_start_height), (chamfer_outer_radius, LID_HEIGHT), (chamfer_inner_radius, LID_HEIGHT), (inner_radius, chamfer_start_height), (inner_radius, RIB_POSITION + RIB_HEIGHT), (inner_radius + RIB_THICKNESS, RIB_POSITION + RIB_HEIGHT), (inner_radius + RIB_THICKNESS, RIB_POSITION), (inner_radius, RIB_POSITION)]
lid = s3d.revolve("lid", profile)
lid = s3d.transform(lid, rx=90)
vent = s3d.box("vent", VENT_SLOT_DEPTH, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT)
vent = s3d.at(vent, x=outer_radius - VENT_SLOT_DEPTH / 2, y=0, z=LID_HEIGHT / 2 - VENT_SLOT_HEIGHT / 2)
s3d.cut(lid, vent)