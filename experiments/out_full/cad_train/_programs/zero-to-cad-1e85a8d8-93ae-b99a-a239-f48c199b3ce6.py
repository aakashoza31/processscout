import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
WALL_THICKNESS = 1.5
CASE_HEIGHT = 15.0
POCKET_LENGTH = 70.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 5.0
FILLET_RADIUS = 1.5
MOUNT_HOLE_DIAMETER = 3.0
EDGE_CLEARANCE = 5.0
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 12.0

body = s3d.box("Case", OUTER_LENGTH, OUTER_WIDTH, CASE_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.pocket(body, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=body.face("top"))
slot_cut_depth = CASE_HEIGHT
slot_y = OUTER_WIDTH / 2 - slot_cut_depth / 2
slot_tool = s3d.box("Side slot cutter", SLOT_WIDTH, slot_cut_depth, SLOT_HEIGHT)
slot_tool = s3d.at(slot_tool, x=0, y=0, z=CASE_HEIGHT / 2)
s3d.cut(body, s3d.at(s3d.copy(slot_tool), y=-slot_y), s3d.at(slot_tool, y=slot_y))
hole_offset_x = POCKET_LENGTH / 2 - EDGE_CLEARANCE
hole_offset_y = POCKET_WIDTH / 2 - EDGE_CLEARANCE
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=CASE_HEIGHT, on=[(-hole_offset_x, -hole_offset_y), (-hole_offset_x, hole_offset_y), (hole_offset_x, -hole_offset_y), (hole_offset_x, hole_offset_y)])