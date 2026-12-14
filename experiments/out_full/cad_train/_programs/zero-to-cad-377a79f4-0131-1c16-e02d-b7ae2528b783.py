import sand3d as s3d
import math

PANEL_WIDTH = 80
PANEL_HEIGHT = 50
PANEL_THICKNESS = 5
HOLE_DIAMETER = 9
HOLE_SPACING = 15
CHAMFER_DIST = 0.5
RIB_THICKNESS = 2
RIB_WIDTH = 10
POCKET_WIDTH = 30
POCKET_HEIGHT = 20
POCKET_DEPTH = 2
MOUNT_HOLE_DIA = 4
MOUNT_OFFSET = 5

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
left_rib = s3d.at(s3d.box("left rib", RIB_WIDTH, RIB_THICKNESS, RIB_THICKNESS), x=-PANEL_WIDTH / 2 + RIB_WIDTH / 2, z=PANEL_THICKNESS)
right_rib = s3d.at(s3d.box("right rib", RIB_WIDTH, RIB_THICKNESS, RIB_THICKNESS), x=PANEL_WIDTH / 2 - RIB_WIDTH / 2, z=PANEL_THICKNESS)
s3d.join(panel, left_rib, right_rib)

arc_r = math.sqrt((POCKET_WIDTH / 4) ** 2 + (POCKET_HEIGHT / 2) ** 2)
arc_angle = math.degrees(math.atan2(POCKET_HEIGHT / 2, POCKET_WIDTH / 4))
pocket = s3d.poly([
    s3d.arc(center=(POCKET_WIDTH / 4, 0), r=arc_r, start=-arc_angle, end=arc_angle),
    s3d.arc(center=(-POCKET_WIDTH / 4, 0), r=arc_r, start=180-arc_angle, end=180+arc_angle)
])
pocket_tool = s3d.at(s3d.extrude("pocket cutter", pocket, POCKET_DEPTH + RIB_THICKNESS), z=PANEL_THICKNESS-POCKET_DEPTH)
s3d.cut(panel, pocket_tool)

s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING))
mount_x = PANEL_WIDTH / 2 - MOUNT_OFFSET
mount_y = PANEL_HEIGHT / 2 - MOUNT_OFFSET
s3d.hole(panel, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y))
s3d.chamfer(panel, CHAMFER_DIST, edges="all", angle=20)