import sand3d as s3d

LENGTH = 70.0
BODY_THICKNESS = 8.0
GRIP_THICKNESS = 6.0
GRIP_HEIGHT = 30.0
SET_SCREW_DIA = 4.0
SET_SCREW_DEPTH = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
RIB_THICKNESS = 3.0
OVERLAP = 0.5

web_start_x = GRIP_THICKNESS - OVERLAP
web_end_x = LENGTH - GRIP_THICKNESS + OVERLAP
web_width = web_end_x - web_start_x
hole_center_x = 0
hole_center_y = 12.92 - 18

body = s3d.extrude("Part", s3d.poly([(-35, -18), (35, -18), (35, -12), (29, -12), (29, 18), (-29, 18), (-29, -12), (-35, -12)]), BODY_THICKNESS)
web = s3d.at(s3d.box("web", web_width, RIB_THICKNESS, BODY_THICKNESS), x=web_start_x + web_width/2-35, y=21-18)
s3d.join(body, web)
s3d.hole(body, SET_SCREW_DIA, on=(hole_center_x, hole_center_y), depth=SET_SCREW_DEPTH)
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, BODY_THICKNESS+2), x=hole_center_x, y=hole_center_y, z=-1)
s3d.cut(body, slot)
