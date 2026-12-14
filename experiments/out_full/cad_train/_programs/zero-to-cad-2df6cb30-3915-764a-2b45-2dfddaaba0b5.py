import sand3d as s3d

BODY_HEIGHT = 30.0
BODY_DIAMETER = 40.0
HEAD_HEIGHT = 10.0
HEAD_DIAMETER = 55.0
FILLET_RADIUS = 5.0
PIN_HEIGHT = 12.0
PIN_DIAMETER = 8.0
NOTCH_RADIUS = 2.0
NOTCH_COUNT = 4
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 3.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 8.0
POCKET_CUT_DEPTH = 3.0
THROUGH_HOLE_DIAMETER = 4.0

body_radius = BODY_DIAMETER / 2
head_radius = HEAD_DIAMETER / 2
total_height = BODY_HEIGHT + HEAD_HEIGHT
arc_center_height = BODY_HEIGHT - FILLET_RADIUS
arc_half_chord = (head_radius - body_radius) / 2
arc_rise = FILLET_RADIUS - (FILLET_RADIUS ** 2 - arc_half_chord ** 2) ** 0.5
shoulder_height = arc_center_height + arc_rise

body = s3d.cylinder("body", BODY_DIAMETER, arc_center_height)
shoulder = s3d.at(s3d.cone("shoulder", BODY_DIAMETER, shoulder_height - arc_center_height, d2=HEAD_DIAMETER), z=arc_center_height)
head = s3d.at(s3d.cylinder("head", HEAD_DIAMETER, total_height - shoulder_height), z=shoulder_height)
s3d.join(body, shoulder, head)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, BODY_HEIGHT * 0.6), x=body_radius - RIB_THICKNESS / 2, z=(BODY_HEIGHT - BODY_HEIGHT * 0.6) / 2)
s3d.join(body, rib)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_CUT_DEPTH, on=body.face("top"))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=30)
