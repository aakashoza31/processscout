import sand3d as s3d
TOTAL_HEIGHT = 40.0
OUTER_RADIUS = 20.0
WALL_THICKNESS = 4.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 20.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 5.0
shell = s3d.tube("parametric_shell", OUTER_RADIUS * 2, (OUTER_RADIUS - WALL_THICKNESS) * 2, TOTAL_HEIGHT)
slot_tool = s3d.box("slot_tool", SLOT_WIDTH, SLOT_HEIGHT, WALL_THICKNESS + 0.2)
s3d.at(slot_tool, x=OUTER_RADIUS - WALL_THICKNESS / 2, z=TOTAL_HEIGHT / 2 + (WALL_THICKNESS + 0.2) / 2)
s3d.fillet(slot_tool, FILLET_RADIUS)
s3d.cut(shell, slot_tool)