import sand3d as s3d

PLATE_WIDTH = 440.0
PLATE_HEIGHT = 520.0
PLATE_DEPTH = 15.0
RIB_WIDTH = 440.0
RIB_DEPTH = 1.0
RIB_HEIGHT = 20.0
POCKET_WIDTH = 438.0
POCKET_HEIGHT = 499.0
POCKET_DEPTH = 1.0
SLOT_WIDTH = 415.0
SLOT_DEPTH = 3.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
rib_profile = s3d.poly([(-RIB_WIDTH / 2, 0), (RIB_WIDTH / 2, 0), (RIB_WIDTH / 2, RIB_DEPTH), (-RIB_WIDTH / 2, RIB_DEPTH)])
rib = s3d.at(s3d.extrude("raised_strip", rib_profile, RIB_HEIGHT), x=0, y=0, z=PLATE_DEPTH)
s3d.join(plate, rib)
pocket_profile = s3d.rect(POCKET_WIDTH, POCKET_HEIGHT)
pocket_tool = s3d.at(s3d.extrude("recess", pocket_profile, POCKET_DEPTH + 1.0), x=-12.57, y=-9.5, z=PLATE_DEPTH - POCKET_DEPTH)
s3d.cut(plate, pocket_tool)
slot_profile = s3d.rect(SLOT_WIDTH, SLOT_DEPTH)
slot_tool = s3d.at(s3d.extrude("through_slot", slot_profile, PLATE_DEPTH + RIB_HEIGHT + 2.0), y=-73.5, z=-1.0)
s3d.cut(plate, slot_tool)
