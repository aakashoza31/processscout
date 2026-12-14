import sand3d as s3d

PANEL_LENGTH = 80.0
PANEL_WIDTH = 60.0
PANEL_THICKNESS = 8.0
WALL_THICKNESS = 1.5
POCKET_LENGTH = 50.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 2.0
TOP_EDGE_FILLET = 2.0
VENT_SLOT_WIDTH = 3.0
MOUNT_HOLE_DIA = 2.0
MOUNT_HOLE_OFFSET = 5.0

inner_length = PANEL_LENGTH - 2 * WALL_THICKNESS
inner_width = PANEL_WIDTH - 2 * WALL_THICKNESS
cavity_height = PANEL_THICKNESS - WALL_THICKNESS
cutter_extra_depth = WALL_THICKNESS
vent_slot_length = PANEL_LENGTH - 2 * WALL_THICKNESS

panel = s3d.box("Panel", PANEL_LENGTH, PANEL_WIDTH, PANEL_THICKNESS)
s3d.fillet(panel, TOP_EDGE_FILLET, edges="top")
s3d.pocket(panel, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=panel.face("top"))
cavity_tool = s3d.box("Cavity cutter", inner_length, inner_width, cavity_height + cutter_extra_depth)
cavity_tool = s3d.at(cavity_tool, z=WALL_THICKNESS)
s3d.cut(panel, cavity_tool)

vent_tool = s3d.box("Vent cutter", vent_slot_length, WALL_THICKNESS + cutter_extra_depth, VENT_SLOT_WIDTH)
front_vent = s3d.at(s3d.copy(vent_tool), y=-PANEL_WIDTH / 2 + (WALL_THICKNESS + cutter_extra_depth) / 2 - cutter_extra_depth, z=PANEL_THICKNESS / 2)
rear_vent = s3d.at(vent_tool, y=PANEL_WIDTH / 2 - (WALL_THICKNESS + cutter_extra_depth) / 2 + cutter_extra_depth, z=PANEL_THICKNESS / 2)
s3d.cut(panel, front_vent, rear_vent)

mount_y = PANEL_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(panel, MOUNT_HOLE_DIA, depth=PANEL_LENGTH + 2 * cutter_extra_depth, on=s3d.grid(1, 2, 0, 2 * mount_y).turn(ry=90))