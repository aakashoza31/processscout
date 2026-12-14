import sand3d as s3d
import math

PANEL_LENGTH = 80.0
PANEL_WIDTH = 60.0
PANEL_THICKNESS = 5.0
HOLE_DIA = 4.0
HOLE_SPACING_X = 10.0
HOLE_SPACING_Y = 10.0
EDGE_MARGIN = 5.0
MOUNT_HOLE_DIA = 6.0
MOUNT_OFFSET = 10.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 3.0
RIB_THICKNESS = 2.0
CHAMFER_DIST = 1.5

panel = s3d.box("Panel", PANEL_LENGTH, PANEL_WIDTH, PANEL_THICKNESS)
inner_x = PANEL_LENGTH - 2 * EDGE_MARGIN
inner_y = PANEL_WIDTH - 2 * EDGE_MARGIN
x_count = int(math.floor(inner_x / HOLE_SPACING_X)) + 1
y_count = int(math.floor(inner_y / HOLE_SPACING_Y)) + 1
panel = s3d.hole(panel, HOLE_DIA, on=s3d.grid(x_count, y_count, HOLE_SPACING_X, HOLE_SPACING_Y))
mounts = s3d.grid(2, 2, PANEL_LENGTH - 2 * MOUNT_OFFSET, PANEL_WIDTH - 2 * MOUNT_OFFSET)
panel = s3d.hole(panel, MOUNT_HOLE_DIA, on=mounts)
boss = s3d.at(s3d.cylinder("Underside boss", BOSS_DIA, BOSS_HEIGHT), z=-BOSS_HEIGHT)
rib_length = PANEL_WIDTH / 2 - 2 * MOUNT_OFFSET
rib1 = s3d.at(s3d.box("Underside rib", PANEL_THICKNESS, rib_length, RIB_THICKNESS), y=PANEL_WIDTH / 4, z=-RIB_THICKNESS)
rib2 = s3d.at(s3d.box("Underside rib", PANEL_THICKNESS, rib_length, RIB_THICKNESS), y=-PANEL_WIDTH / 2 + MOUNT_OFFSET, z=-RIB_THICKNESS)
panel = s3d.join(panel, boss, rib1, rib2)
s3d.chamfer(panel, CHAMFER_DIST, edges="side", angle=30)