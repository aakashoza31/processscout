import sand3d as s3d
BODY_WIDTH = 60.0
BODY_LENGTH = 40.0
BODY_THICKNESS = 8.0
TOP_PLATE_HEIGHT = 15.0
SOCKET_DIAMETER = 12.0
SIDE_SLOT_WIDTH = 5.0
SIDE_SLOT_LENGTH = 30.0
SLOT_OFFSET = 12.0
CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_EDGE = 8.0
TOTAL_HEIGHT = BODY_THICKNESS + TOP_PLATE_HEIGHT
body = s3d.extrude("ZSpacer", s3d.rect(BODY_WIDTH, BODY_LENGTH), TOTAL_HEIGHT)
s3d.hole(body, SOCKET_DIAMETER)
slot_tool = s3d.extrude("slot_tools", s3d.rect(SIDE_SLOT_WIDTH, SIDE_SLOT_LENGTH), TOTAL_HEIGHT + 2 * CHAMFER)
slot_frames = [s3d.Frame((-SLOT_OFFSET, 0, -CHAMFER)), s3d.Frame((SLOT_OFFSET, 0, -CHAMFER))]
slot_tools = s3d.at(slot_tool, on=slot_frames)
s3d.cut(body, slot_tools)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, BODY_LENGTH - 2 * MOUNT_HOLE_EDGE))
s3d.chamfer(body, CHAMFER, edges="side", angle=89.0)