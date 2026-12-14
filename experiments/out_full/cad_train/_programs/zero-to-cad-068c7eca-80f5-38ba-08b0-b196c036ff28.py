import sand3d as s3d

BLOCK_WIDTH = 40
BLOCK_DEPTH = 20
BLOCK_HEIGHT = 30
FLANGE_LENGTH = 60
NOTCH_RADIUS = 5
TAP_HOLE_DIAMETER = 4.5
MOUNT_HOLE_DIAMETER = 6
MOUNT_OFFSET_X = 10
MOUNT_OFFSET_Y = 4
CHAMFER_DISTANCE = 1
POCKET_WIDTH = 30
POCKET_LENGTH = 20
POCKET_DEPTH = 10

half_bw = BLOCK_WIDTH / 2
half_bd = BLOCK_DEPTH / 2
flange_top = half_bd + FLANGE_LENGTH
pocket_center_y = flange_top - POCKET_LENGTH / 2 - 5
notch_center_y = half_bd + FLANGE_LENGTH / 2
profile = s3d.poly([(-half_bw + CHAMFER_DISTANCE, -half_bd), (half_bw - CHAMFER_DISTANCE, -half_bd), (half_bw, -half_bd + CHAMFER_DISTANCE), (half_bw, flange_top - CHAMFER_DISTANCE), (half_bw - CHAMFER_DISTANCE, flange_top), (-half_bw + CHAMFER_DISTANCE, flange_top), (-half_bw, flange_top - CHAMFER_DISTANCE), (-half_bw, -half_bd + CHAMFER_DISTANCE)])
result = s3d.extrude("result", profile, BLOCK_HEIGHT)
s3d.hole(result, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((-MOUNT_OFFSET_X, -half_bd + MOUNT_OFFSET_Y, 0)), s3d.Frame((MOUNT_OFFSET_X, -half_bd + MOUNT_OFFSET_Y, 0))])
s3d.hole(result, TAP_HOLE_DIAMETER, on=s3d.Frame((0, notch_center_y, 0)))
notch = s3d.cylinder("notch", NOTCH_RADIUS * 2, NOTCH_RADIUS * 2 + BLOCK_WIDTH + FLANGE_LENGTH)
notch = s3d.at(notch, x=0, y=notch_center_y, z=BLOCK_HEIGHT - NOTCH_RADIUS * 2)
s3d.cut(result, notch)
pocket_profile = s3d.rect(POCKET_WIDTH, POCKET_LENGTH, chamfer=CHAMFER_DISTANCE)
pocket_tool = s3d.extrude("pocket_tool", pocket_profile, POCKET_DEPTH)
pocket_tool = s3d.at(pocket_tool, x=0, y=pocket_center_y, z=BLOCK_HEIGHT - POCKET_DEPTH)
s3d.cut(result, pocket_tool)