import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_DEPTH = 70.0
PANEL_THICKNESS = 6.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
VENT_WIDTH = 30.0
VENT_HEIGHT = 20.0
VENT_FILLET = 2.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_OFFSET = 10.0
MOUNT_HOLE_SPACING = 50.0
CHAMFER = 0.5

SHIFT_Y = -(PANEL_DEPTH + PANEL_DEPTH - RIB_WIDTH) / 2
panel = s3d.at(s3d.box("panel", PANEL_WIDTH, PANEL_DEPTH, PANEL_THICKNESS), y=SHIFT_Y)
vent_tool = s3d.at(s3d.extrude("vent cutter", s3d.rect(VENT_WIDTH, VENT_HEIGHT, r=VENT_FILLET), PANEL_THICKNESS + RIB_HEIGHT + 2.0), y=SHIFT_Y, z=-1.0)
s3d.cut(panel, vent_tool)
s3d.hole(panel, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=SHIFT_Y-MOUNT_HOLE_OFFSET), depth=PANEL_THICKNESS + RIB_HEIGHT + 2.0)
central_rib = s3d.at(s3d.box("central rib", PANEL_WIDTH, RIB_WIDTH, RIB_HEIGHT), y=SHIFT_Y, z=PANEL_THICKNESS)
left_rib = s3d.at(s3d.box("left rib", RIB_WIDTH, PANEL_DEPTH, RIB_HEIGHT), x=-PANEL_WIDTH/2+RIB_WIDTH/2, y=SHIFT_Y, z=PANEL_THICKNESS)
right_rib = s3d.at(s3d.box("right rib", RIB_WIDTH, PANEL_DEPTH, RIB_HEIGHT), x=PANEL_WIDTH/2-RIB_WIDTH/2, y=SHIFT_Y, z=PANEL_THICKNESS)
s3d.join(panel, central_rib, left_rib, right_rib)
detached_rib = s3d.at(s3d.box("upper rib", PANEL_WIDTH, RIB_WIDTH, RIB_HEIGHT), y=PANEL_DEPTH-RIB_WIDTH/2+SHIFT_Y, z=PANEL_THICKNESS)
s3d.chamfer(panel, CHAMFER, angle=30)
s3d.chamfer(detached_rib, CHAMFER, angle=30)