import sand3d as s3d

CROSS_CONNECTOR_LENGTH = 80.0
CROSS_CONNECTOR_WIDTH = 20.0
CROSS_CONNECTOR_THICKNESS = 10.0
SQUARE_TUBE_OUTER = 30.0
SQUARE_TUBE_WALL = 3.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 6.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
EDGE_CHAMFER = 0.5

INNER_SQUARE_WIDTH = SQUARE_TUBE_OUTER - 2 * SQUARE_TUBE_WALL
CUTTER_CLEARANCE = EDGE_CHAMFER
THROUGH_CUTTER_HEIGHT = CROSS_CONNECTOR_THICKNESS + 2 * CUTTER_CLEARANCE
SLOT_CUTTER_HEIGHT = SLOT_DEPTH + 2 * CUTTER_CLEARANCE

base = s3d.extrude("cross connector", s3d.rect(CROSS_CONNECTOR_LENGTH, CROSS_CONNECTOR_WIDTH), CROSS_CONNECTOR_THICKNESS)
vertical_arm = s3d.extrude("vertical arm", s3d.rect(CROSS_CONNECTOR_WIDTH, CROSS_CONNECTOR_LENGTH), CROSS_CONNECTOR_THICKNESS)
s3d.join(base, vertical_arm)
center = s3d.extrude("central square", s3d.rect(SQUARE_TUBE_OUTER, SQUARE_TUBE_OUTER), CROSS_CONNECTOR_THICKNESS)
s3d.join(base, center)
inner = s3d.at(s3d.extrude("inner square cutter", s3d.rect(INNER_SQUARE_WIDTH, INNER_SQUARE_WIDTH), THROUGH_CUTTER_HEIGHT), z=-CUTTER_CLEARANCE)
s3d.cut(base, inner)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_CUTTER_HEIGHT)
slot_tool = s3d.at(slot_tool, z=CROSS_CONNECTOR_THICKNESS - SLOT_DEPTH - CUTTER_CLEARANCE)
slot_frames = [s3d.Frame((CROSS_CONNECTOR_LENGTH / 2, 0, 0)), s3d.Frame((-CROSS_CONNECTOR_LENGTH / 2, 0, 0)), s3d.Frame((0, CROSS_CONNECTOR_LENGTH / 2, 0)), s3d.Frame((0, -CROSS_CONNECTOR_LENGTH / 2, 0))]
s3d.cut(base, s3d.at(slot_tool, on=slot_frames))
mount_hole_radius = CROSS_CONNECTOR_LENGTH / 2 - MOUNT_HOLE_OFFSET
hole_frames = [s3d.Frame((mount_hole_radius, 0, 0)), s3d.Frame((-mount_hole_radius, 0, 0)), s3d.Frame((0, mount_hole_radius, 0)), s3d.Frame((0, -mount_hole_radius, 0))]
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(base, EDGE_CHAMFER, edges="side")