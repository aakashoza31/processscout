import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
WEB_THICKNESS = 6.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 4.0
HOLE_SPACING = 20.0
HOLE_FIRST_OFFSET = 10.0
CHAMFER_SIZE = 1.0

inner_width = LEG_WIDTH - WEB_THICKNESS
cutter_extra = 1.0
slot_depth = WEB_THICKNESS + cutter_extra
start_z = -LEG_WIDTH / 2 + WEB_THICKNESS + HOLE_FIRST_OFFSET
array_center_offset = (4 - 1) * HOLE_SPACING / 2
hole_offsets = [-array_center_offset, -array_center_offset + HOLE_SPACING, -array_center_offset + 2 * HOLE_SPACING, -array_center_offset + 3 * HOLE_SPACING]

body = s3d.box("Body", LEG_WIDTH, LEG_WIDTH, LEG_LENGTH)
s3d.pocket(body, s3d.rect(inner_width, inner_width), depth=WEB_THICKNESS, on=body.face("top"))
s3d.cut(body, s3d.at(s3d.box("X slot cutter", slot_depth, SLOT_LENGTH, SLOT_WIDTH), x=LEG_WIDTH / 2 - slot_depth / 2, z=LEG_LENGTH / 2 - SLOT_WIDTH / 2))
s3d.cut(body, s3d.at(s3d.box("Y slot cutter", SLOT_LENGTH, slot_depth, SLOT_WIDTH), y=LEG_WIDTH / 2 - slot_depth / 2, z=LEG_LENGTH / 2 - SLOT_WIDTH / 2))
s3d.chamfer(body, CHAMFER_SIZE, edges="side")

x_frames = [s3d.Frame((LEG_WIDTH / 2, y, LEG_LENGTH / 2 + start_z + y), normal=(1, 0, 0)) for y in hole_offsets]
s3d.hole(body, HOLE_DIAMETER, on=x_frames, cbore=(CBORE_DIAMETER, COUNTERBORE_DEPTH))
y_frames = [s3d.Frame((start_z + x, LEG_WIDTH / 2, LEG_LENGTH / 2), normal=(0, 1, 0)) for x in hole_offsets]
s3d.hole(body, HOLE_DIAMETER, on=y_frames, cbore=(CBORE_DIAMETER, COUNTERBORE_DEPTH))