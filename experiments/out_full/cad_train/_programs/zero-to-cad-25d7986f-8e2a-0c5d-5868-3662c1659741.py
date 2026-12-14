import sand3d as s3d
import math

BLOCK_LENGTH = 80
BLOCK_WIDTH = 50
BLOCK_HEIGHT = 30
WALL_THICKNESS = 3
CUT_CIRCLE_DIAMETER = 16
RIB_THICKNESS = 5
RIB_FACE_WIDTH = 12
RIB_FACE_HEIGHT = BLOCK_HEIGHT * 0.5
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_OFFSET = 10
CHAMFER_DISTANCE = 1

housing = s3d.box("Housing", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
inner_length = BLOCK_LENGTH - 2 * WALL_THICKNESS
inner_width = BLOCK_WIDTH - 2 * WALL_THICKNESS
cavity = s3d.box("Cavity", inner_length, inner_width, BLOCK_HEIGHT)
post_clearance = s3d.cylinder("Post clearance", CUT_CIRCLE_DIAMETER + 2 * WALL_THICKNESS, BLOCK_HEIGHT)
s3d.cut(cavity, post_clearance)
s3d.cut(housing, cavity)
s3d.hole(housing, CUT_CIRCLE_DIAMETER)
rib_x = s3d.box("Side rib", RIB_THICKNESS, RIB_FACE_WIDTH, RIB_FACE_HEIGHT)
rib_y = s3d.box("Side rib", RIB_FACE_WIDTH, RIB_THICKNESS, RIB_FACE_HEIGHT)
ribs_x = s3d.at(rib_x, on=[s3d.Frame((BLOCK_LENGTH / 2 + RIB_THICKNESS / 2, 0, (BLOCK_HEIGHT - RIB_FACE_HEIGHT) / 2)), s3d.Frame((-BLOCK_LENGTH / 2 - RIB_THICKNESS / 2, 0, (BLOCK_HEIGHT - RIB_FACE_HEIGHT) / 2))])
ribs_y = s3d.at(rib_y, on=[s3d.Frame((0, BLOCK_WIDTH / 2 + RIB_THICKNESS / 2, (BLOCK_HEIGHT - RIB_FACE_HEIGHT) / 2)), s3d.Frame((0, -BLOCK_WIDTH / 2 - RIB_THICKNESS / 2, (BLOCK_HEIGHT - RIB_FACE_HEIGHT) / 2))])
s3d.join(housing, ribs_x, ribs_y)
s3d.chamfer(housing, CHAMFER_DISTANCE, angle=20)