import sand3d as s3d

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 70.0
PANEL_THICKNESS = 2.0
HOLE_DIAMETER = 8.2
HOLE_SPACING = 15.0
HOLE_COUNT = 5
CORNER_RADIUS = 0.8
RIB_THICKNESS = 2.0
RIB_SPACING = 12.0
CHAMFER_SIZE = 0.2
EDGE_MARGIN = 12.0
MOUNT_SPACING = 10.0
MOUNT_DIA = 5.0
BACK_PLATE_THICKNESS = 0.5

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
s3d.fillet(panel, CORNER_RADIUS, edges="top")
hole_start = -PANEL_WIDTH / 2 + EDGE_MARGIN + HOLE_DIAMETER / 2
hole_frames = [s3d.Frame((hole_start + i * HOLE_SPACING, 0, 0)) for i in range(HOLE_COUNT)]
s3d.hole(panel, HOLE_DIAMETER, on=hole_frames)
mount_x = PANEL_WIDTH / 2 - EDGE_MARGIN - MOUNT_SPACING
mount_y = PANEL_HEIGHT / 2 - EDGE_MARGIN - MOUNT_SPACING
mount_frames = [s3d.Frame((mount_x, mount_y, 0)), s3d.Frame((mount_x-MOUNT_SPACING, mount_y, 0)), s3d.Frame((mount_x, mount_y-MOUNT_SPACING, 0)), s3d.Frame((mount_x-MOUNT_SPACING, mount_y-MOUNT_SPACING, 0))]
s3d.hole(panel, MOUNT_DIA, on=mount_frames)

back = s3d.box("back_plate", PANEL_WIDTH, PANEL_HEIGHT, BACK_PLATE_THICKNESS)
slot_width = RIB_SPACING - RIB_THICKNESS
slot_frames = [s3d.Frame((-PANEL_WIDTH/2 + EDGE_MARGIN + i*RIB_SPACING, 0, 0)) for i in (1, 2, 3, 4, 5)]
s3d.pocket(back, s3d.rect(slot_width, PANEL_HEIGHT - 2*EDGE_MARGIN), depth=BACK_PLATE_THICKNESS, on=slot_frames)
s3d.at(panel, z=BACK_PLATE_THICKNESS)
s3d.join(panel, back)
s3d.chamfer(panel, CHAMFER_SIZE, edges="top")