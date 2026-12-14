import sand3d as s3d

BODY_LENGTH = 80.0
BODY_DIAMETER = 30.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_COUNT = 4
CHAMFER_DISTANCE = 0.2

body_radius = BODY_DIAMETER / 2
inner_radius = body_radius - WALL_THICKNESS
slot_center_x = body_radius - WALL_THICKNESS - SLOT_WIDTH / 2
hole_center_radius = body_radius - WALL_THICKNESS - HOLE_DIAMETER / 2
cutter_depth = BODY_DIAMETER
inner_cavity_length = BODY_LENGTH - 2 * WALL_THICKNESS

body = s3d.cylinder("Body", BODY_DIAMETER, BODY_LENGTH)
s3d.cut(body, s3d.at(s3d.cylinder("Inner cavity", inner_radius * 2, inner_cavity_length), z=WALL_THICKNESS))
slot = s3d.at(s3d.box("Longitudinal slot", cutter_depth, SLOT_WIDTH, BODY_LENGTH), x=slot_center_x, z=-BODY_LENGTH / 2)
s3d.cut(body, slot)
hole_tool = s3d.at(s3d.cylinder("Pressure hole tool", HOLE_DIAMETER, cutter_depth), rx=90)
hole_frames = [s3d.Frame((0, hole_center_radius, -BODY_LENGTH / 2 + HOLE_SPACING)), s3d.Frame((0, hole_center_radius, -BODY_LENGTH / 2 + 2 * HOLE_SPACING)), s3d.Frame((0, hole_center_radius, -BODY_LENGTH / 2 + 3 * HOLE_SPACING)), s3d.Frame((0, hole_center_radius, -BODY_LENGTH / 2 + 4 * HOLE_SPACING))]
s3d.cut(body, s3d.at(hole_tool, on=hole_frames))
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
