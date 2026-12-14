import sand3d as s3d

LINEAR_WIDTH = 70.0
DEPTH = 30.0
HEIGHT = 40.0
ARC_RADIUS = 12.0
KEY_SLOT_OFFSET = 20.0
KEY_SLOT_WIDTH = 15.0
KEY_SLOT_DEPTH = 8.0
CHAMFER_DISTANCE = 3.0
CHAMFER_ANGLE = 30.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_HEAD_DIAMETER = 7.0
BOLT_HEAD_HEIGHT = 3.5
BOLT_MARGIN = 10.0

half_width = LINEAR_WIDTH / 2
half_height = HEIGHT / 2
front_tangent = half_width - ARC_RADIUS
side_tangent = half_height - ARC_RADIUS
body = s3d.extrude("Body", s3d.poly([
    (-half_width, -half_height),
    (front_tangent, -half_height),
    s3d.arc((front_tangent, -side_tangent), ARC_RADIUS, start=-90, end=0),
    s3d.arc((front_tangent, side_tangent), ARC_RADIUS, start=0, end=90),
    (-half_width, half_height),
]), DEPTH)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=CHAMFER_ANGLE)
key_cutter_depth = DEPTH + CHAMFER_DISTANCE + 1
key_cutter = s3d.box("KeySlotCutter", key_cutter_depth, KEY_SLOT_DEPTH, KEY_SLOT_WIDTH)
key_cutter = s3d.at(key_cutter, x=half_width-key_cutter_depth/2, y=KEY_SLOT_OFFSET, z=-KEY_SLOT_WIDTH/2)
s3d.cut(body, key_cutter)
s3d.hole(body, BOLT_HOLE_DIAMETER, depth=DEPTH+CHAMFER_DISTANCE, cbore=(BOLT_HEAD_DIAMETER, BOLT_HEAD_HEIGHT+CHAMFER_DISTANCE), on=s3d.grid(2, 2, LINEAR_WIDTH-2*BOLT_MARGIN, HEIGHT-2*BOLT_MARGIN))