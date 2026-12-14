import sand3d as s3d
import math

OVERALL_LENGTH = 80
OVERALL_WIDTH = 30
THICKNESS = 4
CLIP_HEIGHT = 12

result = s3d.extrude("ClipProfile", s3d.poly([
    (-OVERALL_LENGTH / 2, -OVERALL_WIDTH / 2),
    (OVERALL_LENGTH / 2, -OVERALL_WIDTH / 2),
    (OVERALL_LENGTH / 2, OVERALL_WIDTH / 2 - CLIP_HEIGHT),
    s3d.arc(
        center=(OVERALL_LENGTH / 2 - CLIP_HEIGHT * 3 / 4, OVERALL_WIDTH / 2 - CLIP_HEIGHT * 3 / 4),
        r=CLIP_HEIGHT * 3 / 4,
        start=math.degrees(math.atan2(-CLIP_HEIGHT / 4, CLIP_HEIGHT * 3 / 4)),
        end=math.degrees(math.atan2(CLIP_HEIGHT * 3 / 4, -CLIP_HEIGHT / 4)),
    ),
    (-OVERALL_LENGTH / 2, OVERALL_WIDTH / 2),
]), THICKNESS)