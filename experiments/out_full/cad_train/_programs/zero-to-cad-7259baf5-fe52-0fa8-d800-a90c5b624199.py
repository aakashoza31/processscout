import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 30
PANEL_THICKNESS = 2
HOLE_DIAMETER = 4
HOLE_COUNT = 9
HOLE_SPACING = 6
RIB_WIDTH = 5
RIB_HEIGHT = PANEL_HEIGHT - 4
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 6
MARGIN = 5

base = s3d.box("base", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="all", angle=30)
rib_profile = s3d.poly([
    (-RIB_WIDTH / 2, -RIB_HEIGHT / 2),
    (RIB_WIDTH / 2, -RIB_HEIGHT / 2),
    (RIB_WIDTH / 2, RIB_HEIGHT / 4),
    s3d.arc(through=(RIB_WIDTH / 2 + 1, RIB_HEIGHT / 2), to=(0, RIB_HEIGHT / 2 + 2)),
    (-RIB_WIDTH / 2, RIB_HEIGHT / 2 + 2),
])
rib = s3d.extrude("rib", rib_profile, PANEL_THICKNESS)
s3d.at(rib, z=PANEL_THICKNESS / 2)
s3d.chamfer(rib, CHAMFER_SIZE, edges="all", angle=30)
s3d.join(base, rib)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MARGIN, 2 * MARGIN))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))