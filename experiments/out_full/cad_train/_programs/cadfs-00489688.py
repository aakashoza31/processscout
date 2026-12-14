import sand3d as s3d
import math
OUTER_RADIUS = 8.0
BASE_HEIGHT = 3.0
POCKET_DEPTH = 2.0
ARM_HALF_WIDTH = 0.5
ARM_REACH = 3.25
SEGMENTS = 128
body = s3d.cylinder("Disk", OUTER_RADIUS * 2, BASE_HEIGHT)
a = math.degrees(math.atan2(ARM_HALF_WIDTH, ARM_REACH))
sector = s3d.poly([s3d.arc(r=OUTER_RADIUS, start=a, end=90-a), (ARM_REACH*math.cos(math.radians(90-a)), ARM_REACH*math.sin(math.radians(90-a))), s3d.arc(r=ARM_REACH, start=90-a, end=a), (OUTER_RADIUS*math.cos(math.radians(a)), OUTER_RADIUS*math.sin(math.radians(a)))])
cutter = s3d.extrude("Pocket", sector, POCKET_DEPTH)
cutter = s3d.at(cutter, z=BASE_HEIGHT-POCKET_DEPTH)
s3d.cut(body, s3d.at(cutter, on=s3d.ring(4, 0)))