import sand3d as s3d

WIDTH = 60
LENGTH = 104
THICKNESS = 15
RAIL_WIDTH = 12
WEB_WIDTH = 8
WEB_LENGTH = 82
SLOT_LENGTH = 18
SLOT_WIDTH = 2
SLOT_DEPTH = 2

rail_y = (LENGTH - RAIL_WIDTH) / 2
left_rail = s3d.at(s3d.box("left rail", WIDTH, RAIL_WIDTH, THICKNESS), x=0, y=-rail_y)
right_rail = s3d.at(s3d.box("right rail", WIDTH, RAIL_WIDTH, THICKNESS), x=0, y=rail_y)
web = s3d.at(s3d.box("web", WEB_WIDTH, WEB_LENGTH, THICKNESS), x=0)
part = s3d.join(left_rail, right_rail, web)
slot = s3d.at(s3d.box("slot tool", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH), x=0, y=0, z=THICKNESS-SLOT_DEPTH)
s3d.cut(part, slot)
