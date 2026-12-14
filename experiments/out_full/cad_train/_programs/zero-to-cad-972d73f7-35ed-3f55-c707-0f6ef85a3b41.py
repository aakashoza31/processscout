import sand3d as s3d

THICKNESS = 2.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
CHAMFER = 0.5

profile = s3d.poly([
    (-TAB_WIDTH / 2 + CHAMFER, -TAB_HEIGHT / 2),
    (TAB_WIDTH / 2 - CHAMFER, -TAB_HEIGHT / 2),
    (TAB_WIDTH / 2, -TAB_HEIGHT / 2 + CHAMFER),
    (TAB_WIDTH / 2, TAB_HEIGHT / 2 - CHAMFER),
    (TAB_WIDTH / 2 - CHAMFER, TAB_HEIGHT / 2),
    (-TAB_WIDTH / 2 + CHAMFER, TAB_HEIGHT / 2),
    (-TAB_WIDTH / 2, TAB_HEIGHT / 2 - CHAMFER),
    (-TAB_WIDTH / 2, -TAB_HEIGHT / 2 + CHAMFER),
])
tab = s3d.extrude("Tab", profile, THICKNESS)