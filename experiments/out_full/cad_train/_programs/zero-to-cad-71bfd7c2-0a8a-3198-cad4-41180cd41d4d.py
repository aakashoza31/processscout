import sand3d as s3d

TOTAL_WIDTH = 80
TOTAL_HEIGHT = 60
DEPTH = 10
OUTER_WALL_THICKNESS = 2
INNER_WALL_THICKNESS = 1
INNER_WIDTH = 80 - 2 * 2
INNER_HEIGHT = 60 - 2 * 2
EDGE_CHAMFER = 0.5
TAB_WIDTH = 10
TAB_HEIGHT = 30
MOUNT_HOLE_DIA = 4.5
MOUNT_HOLE_HEAD_DIA = 8.6
MOUNT_HOLE_HEAD_ANGLE = 90
MOUNT_HOLE_SPACING = 30
CABLE_HOLE_DIAMETER = 8
CABLE_HOLE_CENTER_Y = 10

frame = s3d.at(s3d.extrude("frame", s3d.rect(TOTAL_WIDTH, TOTAL_HEIGHT), DEPTH), x=-TAB_WIDTH / 2)
tab = s3d.at(s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), DEPTH), x=TOTAL_WIDTH / 2)
s3d.join(frame, tab)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(INNER_WIDTH, INNER_HEIGHT), DEPTH + 2), x=-TAB_WIDTH / 2, z=-1)
s3d.cut(frame, cavity)
s3d.chamfer(frame, EDGE_CHAMFER, edges="side")