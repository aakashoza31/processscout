import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 40.0
PANEL_THICKNESS = 8.0
RIB_WIDTH = 60.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 6.0
MOUNT_OFFSET = 30.0
HOLE_DIA = 4.5
CHAMFER = 0.2

panel = s3d.box("HeaterGuard", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.chamfer(panel, CHAMFER)
slots = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), PANEL_THICKNESS + 0.2)
slots = s3d.at(slots, on=s3d.grid(10, 3, SLOT_WIDTH * 2, SLOT_HEIGHT * 2).move(y=-2), z=-0.1)
s3d.cut(panel, slots)
