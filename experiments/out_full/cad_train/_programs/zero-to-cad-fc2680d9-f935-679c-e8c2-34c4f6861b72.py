import sand3d as s3d

CLAMP_WIDTH = 80.0
CLAMP_HEIGHT = 40.0
BODY_THICKNESS = 8.0
POCKET_DIA = 30.0
BOLT_DIA = 6.0
COUNTERBORE_DIA = 12.0
COUNTERBORE_DEPTH = 5.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 30.0

opening_cut_width = CLAMP_WIDTH - BODY_THICKNESS
opening_cut_height = CLAMP_HEIGHT - 2 * BODY_THICKNESS
offset_x = -CLAMP_WIDTH / 2 + BODY_THICKNESS + opening_cut_width / 2
rib_spacing = opening_cut_height / 4
inner_face_x = -CLAMP_WIDTH / 2 + BODY_THICKNESS
clearance = BODY_THICKNESS / 10
cutter_depth = BODY_THICKNESS + clearance

body = s3d.extrude("body", s3d.rect(CLAMP_WIDTH, CLAMP_HEIGHT), BODY_THICKNESS)
body = s3d.at(body, z=RIB_HEIGHT/2)
opening = s3d.extrude("opening", s3d.rect(opening_cut_width, opening_cut_height), cutter_depth)
opening = s3d.at(opening, x=offset_x, z=RIB_HEIGHT/2 + (BODY_THICKNESS-cutter_depth)/2)
s3d.cut(body, opening)
s3d.hole(body, POCKET_DIA, on=(offset_x, 0))
rib = s3d.extrude("rib", s3d.rect(BODY_THICKNESS, RIB_THICKNESS), RIB_HEIGHT)
rib = s3d.at(rib, x=inner_face_x - BODY_THICKNESS / 2)
ribs = s3d.at(rib, on=s3d.grid(1, 4, 0, rib_spacing).move(y=-CLAMP_HEIGHT/2 + BODY_THICKNESS + rib_spacing))
s3d.join(body, ribs)
s3d.hole(body, MOUNT_HOLE_DIA, on=[(-CLAMP_WIDTH/2 + BODY_THICKNESS/2, CLAMP_HEIGHT/2-MOUNT_SPACING/2), (-CLAMP_WIDTH/2 + BODY_THICKNESS/2, -CLAMP_HEIGHT/2+MOUNT_SPACING/2)])