import sand3d as s3d

BASE_RADIUS = 30.0
STEP_HEIGHT = 10.0
DOME_HEIGHT = 60.0
SCALE_FACTOR = 0.85
FILLET_RADIUS = 2.0
CLIP_WIDTH = 8.0
CLIP_THICKNESS = 4.0
CLIP_LENGTH = 12.0
CLIP_OFFSET = 2.0
CLIP_Z = 30.0
NUMBER_OF_CLIPS = 8

body = s3d.loft("parametric_dome",
    s3d.at(s3d.circle(2 * BASE_RADIUS), z=0),
    s3d.at(s3d.circle(2 * BASE_RADIUS * SCALE_FACTOR), z=STEP_HEIGHT),
    s3d.at(s3d.circle(2 * BASE_RADIUS * SCALE_FACTOR ** 2), z=2 * STEP_HEIGHT),
    s3d.at(s3d.circle(2 * BASE_RADIUS * SCALE_FACTOR ** 3), z=3 * STEP_HEIGHT),
    s3d.at(s3d.circle(2 * BASE_RADIUS * SCALE_FACTOR ** 4), z=4 * STEP_HEIGHT),
    s3d.at(s3d.circle(2 * BASE_RADIUS * SCALE_FACTOR ** 5), z=5 * STEP_HEIGHT),
    s3d.at(s3d.circle(2 * BASE_RADIUS * SCALE_FACTOR ** 6), z=DOME_HEIGHT)
)
clips = s3d.at(s3d.box("clip", CLIP_WIDTH, CLIP_THICKNESS, CLIP_LENGTH),
    on=s3d.ring(NUMBER_OF_CLIPS, BASE_RADIUS * SCALE_FACTOR ** 6 + CLIP_OFFSET), z=CLIP_Z)
s3d.join(body, clips)