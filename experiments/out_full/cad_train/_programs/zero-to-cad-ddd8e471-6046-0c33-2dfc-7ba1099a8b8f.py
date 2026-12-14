import sand3d as s3d
import math

HUB_RADIUS = 12.0
HUB_HEIGHT = 8.0
GEAR_OUTER_RADIUS = 30.0
CONE_ANGLE_DEG = 45.0
TOOTH_COUNT = 16
TOOTH_WIDTH = 5.0
TOOTH_DEPTH = 5.0
BORE_DIAMETER = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_OFFSET = 15.0
CHAMFER_SIZE = 0.8

cone_height = GEAR_OUTER_RADIUS / math.tan(math.radians(CONE_ANGLE_DEG))
body = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
cone = s3d.at(s3d.cone("gear taper", HUB_RADIUS * 2, cone_height, d2=GEAR_OUTER_RADIUS * 2), z=HUB_HEIGHT)
s3d.join(body, cone)
tooth = s3d.box("tooth cutter", TOOTH_WIDTH, cone_height, TOOTH_DEPTH)
tooth = s3d.at(tooth, x=HUB_RADIUS + TOOTH_WIDTH / 2, z=HUB_HEIGHT)
tooth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0))
s3d.cut(body, tooth)
s3d.hole(body, BORE_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIA, on=[(MOUNT_OFFSET, 0), (-MOUNT_OFFSET, 0)])