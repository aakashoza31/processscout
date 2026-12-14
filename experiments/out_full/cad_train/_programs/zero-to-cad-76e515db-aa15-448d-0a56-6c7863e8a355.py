import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 50
PANEL_THICKNESS = 3
PANEL_CHAMFER = 0.5
HOLE_DIAMETER = 3
HOLE_COUNT = 9
HOLE_MARGIN = 10
HOLE_SPACING = (PANEL_WIDTH - 2 * HOLE_MARGIN) / (HOLE_COUNT - 1)
RIB_LENGTH = 30
RIB_WIDTH = 12
RIB_HEIGHT = 2
POCKET_WIDTH = 20
POCKET_DEPTH = 1.5
POCKET_OFFSET_X = 20

base = s3d.box("Base", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
pocket_center_x = -PANEL_WIDTH / 2 + POCKET_OFFSET_X
pocket = s3d.rect(POCKET_WIDTH, PANEL_HEIGHT / 2)
s3d.pocket(base, pocket, depth=POCKET_DEPTH, on=s3d.Frame((pocket_center_x, 0, PANEL_THICKNESS)))
s3d.chamfer(base, PANEL_CHAMFER, angle=10)
rib_profile = s3d.slot(RIB_LENGTH + RIB_WIDTH, RIB_WIDTH)
rib = s3d.extrude("Rib", rib_profile, RIB_HEIGHT + 0.001)
rib = s3d.at(rib, z=PANEL_THICKNESS / 2 - 0.001)
s3d.join(base, rib)