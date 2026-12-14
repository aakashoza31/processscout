import sand3d as s3d

OUTER_DIAMETER = 80
THICKNESS = 10
CENTRAL_HOLE_DIAMETER = 20
SLOT_LENGTH = 20
SLOT_WIDTH = 6
SLOT_OFFSET_RADIUS = 25
MOUNT_HOLE_DIAMETER = 6
MOUNT_HOLE_OFFSET = 35
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
RIB_HEIGHT = 2
RIB_WIDTH = 4
RIB_COUNT = 6
RIB_RADIUS = OUTER_DIAMETER / 2 - 5

base = s3d.at(s3d.cylinder("parametric_part", OUTER_DIAMETER, THICKNESS), z=RIB_HEIGHT)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET, start=45))
slot_tool = s3d.extrude("slot_cutters", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), THICKNESS + 2 * RIB_HEIGHT + 2)
slot_tool = s3d.at(slot_tool, z=0)
slot_tools = s3d.at(slot_tool, on=s3d.ring(4, SLOT_OFFSET_RADIUS))
s3d.cut(base, slot_tools)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, RIB_RADIUS), z=0)
s3d.join(base, ribs)