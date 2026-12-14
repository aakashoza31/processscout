import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 40.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 3.0
CHAMFER_SIZE = 1.0
GUIDE_WIDTH = 10.0
GUIDE_HEIGHT = 20.0
GUIDE_SPACING = 25.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 60.0
MOUNT_HOLE_OFFSET = 5.0

body = s3d.at(s3d.extrude("BatteryHolder", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), OUTER_HEIGHT), z=34.0)
cavity_width = OUTER_WIDTH - 2 * WALL_THICKNESS
cavity_depth = OUTER_DEPTH - 2 * WALL_THICKNESS
cavity_height = OUTER_HEIGHT - WALL_THICKNESS + 1.0
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(cavity_width, cavity_depth), cavity_height), z=37.0)
s3d.cut(body, cavity)
guide_depth = OUTER_DEPTH - 2 * WALL_THICKNESS
guide = s3d.at(s3d.extrude("guide", s3d.rect(GUIDE_WIDTH, GUIDE_HEIGHT), guide_depth + 0.01), z=0.0)
guides = s3d.at(guide, on=s3d.grid(2, 1, GUIDE_SPACING))
s3d.join(body, guides)
s3d.chamfer(body, CHAMFER_SIZE, edges="side")