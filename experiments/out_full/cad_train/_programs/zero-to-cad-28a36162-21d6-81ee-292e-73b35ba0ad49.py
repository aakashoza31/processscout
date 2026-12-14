import sand3d as s3d
import math

CLIP_WALL = 1.5
CLIP_HEIGHT = 12.0
CLIP_LENGTH = 30.0
CLIP_ARC_RADIUS = 4.0
CLIP_CHAMFER = 0.5

radius = (CLIP_LENGTH**2 + CLIP_ARC_RADIUS**2) / (2 * CLIP_ARC_RADIUS)
cy = CLIP_HEIGHT - math.sqrt(radius**2 - (CLIP_LENGTH / 2)**2)
left_angle = math.degrees(math.atan2(CLIP_HEIGHT - cy, -CLIP_LENGTH / 2))
right_angle = math.degrees(math.atan2(CLIP_HEIGHT - cy, CLIP_LENGTH / 2))
profile = s3d.poly([(0, 0), (0, CLIP_HEIGHT), s3d.arc(center=(CLIP_LENGTH/2, cy), r=radius, start=left_angle, end=right_angle), (CLIP_LENGTH, 0)])
clip = s3d.extrude("Clip", profile, CLIP_WALL)
s3d.chamfer(clip, CLIP_CHAMFER, angle=45)