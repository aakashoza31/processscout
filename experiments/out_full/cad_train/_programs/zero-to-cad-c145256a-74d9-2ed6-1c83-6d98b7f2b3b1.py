import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_HEIGHT = 6.0
BASE_CORNER_RADIUS = 5.0
CLIP_RADIUS = 12.0
CLIP_THICKNESS = 4.0
CLIP_HEIGHT = 30.0
SPRING_ARM_LENGTH = 12.0
SPRING_ARM_THICKNESS = 3.0
FILLET_EDGE_RADIUS = 1.5

base = s3d.extrude("BasePlate", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_HEIGHT)
s3d.at(base, y=BASE_DEPTH / 4)
clip_profile = s3d.poly([
    (0, 0),
    (CLIP_RADIUS, 0),
    (CLIP_RADIUS, CLIP_HEIGHT - SPRING_ARM_LENGTH),
    s3d.arc(center=(1.5, 27), r=math.sqrt(189), start=-40.6013, end=12.5288),
    (0, CLIP_HEIGHT),
])
clip = s3d.revolve("Clip", clip_profile)
s3d.at(clip, y=-BASE_DEPTH / 4, z=BASE_HEIGHT)
s3d.fillet(clip, FILLET_EDGE_RADIUS)
s3d.join(base, clip)