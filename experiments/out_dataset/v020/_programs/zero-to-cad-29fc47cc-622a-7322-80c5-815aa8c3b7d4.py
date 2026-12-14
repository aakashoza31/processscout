import sand3d as s3d

PANEL_LENGTH = 100.0
PANEL_HEIGHT = 30.0
THICKNESS = 3.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_EDGE_DIST = 5.0
MOUNT_HOLE_SPACING = 40.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 12.0
RIB_SPACING = 15.0

panel = s3d.extrude("panel", s3d.poly([
    (PANEL_LENGTH / 2, -PANEL_HEIGHT / 2),
    (PANEL_LENGTH / 2, PANEL_HEIGHT / 2),
    s3d.arc(center=(PANEL_LENGTH / 4, -PANEL_HEIGHT / 2 + 3.75), r=36.25, start=46.4, end=133.6),
    (0, PANEL_HEIGHT / 2),
    s3d.arc(center=(-PANEL_LENGTH / 4, -PANEL_HEIGHT / 2 + 3.75), r=36.25, start=46.4, end=133.6),
    (-PANEL_LENGTH / 2, PANEL_HEIGHT / 2),
    (-PANEL_LENGTH / 2, -PANEL_HEIGHT / 2),
]), THICKNESS)
s3d.hole(panel, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, PANEL_LENGTH - 2 * MOUNT_HOLE_EDGE_DIST).move(y=-PANEL_HEIGHT / 2))
s3d.chamfer(panel, CHAMFER_SIZE, angle=30)