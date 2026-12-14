import sand3d as s3d

PANEL_LENGTH = 80.0
PANEL_WIDTH = 50.0
PANEL_THICKNESS = 4.0
WALL_THICKNESS = 0.9
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING_X = 60.0
MOUNT_HOLE_SPACING_Y = 30.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_SPACING = 15.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 20.0
SLOT_DEPTH = 2.0

panel = s3d.extrude("panel", s3d.rect(PANEL_LENGTH, PANEL_WIDTH, chamfer=CHAMFER_SIZE), PANEL_THICKNESS)
cavity = s3d.extrude("cavity", s3d.rect(PANEL_LENGTH - 2 * WALL_THICKNESS, PANEL_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), PANEL_THICKNESS - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(panel, cavity)
s3d.hole(panel, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
slot_tool = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, SLOT_DEPTH), PANEL_THICKNESS)
s3d.cut(panel, slot_tool)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, PANEL_WIDTH - 2 * WALL_THICKNESS), RIB_HEIGHT)
rib_start = -PANEL_LENGTH / 2 + WALL_THICKNESS + RIB_SPACING / 2
ribs = s3d.at(rib, on=s3d.grid(5, 1, RIB_SPACING).move(x=rib_start + 2 * RIB_SPACING))
ribs = s3d.at(ribs, z=WALL_THICKNESS)
s3d.join(panel, ribs)
