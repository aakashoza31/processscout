import sand3d as s3d

BODY_DIAMETER = 30.0
BODY_LENGTH = 40.0
BARB_OUTER_DIAMETER = 45.0
BARB_LENGTH = 15.0
NUM_BARBS = 3
GRIP_LENGTH = 12.0
GRIP_DIAMETER = 28.0
THREAD_DIAMETER = 20.0
THREAD_LENGTH = 15.0
KNURL_COUNT = 12
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.5
CLIP_TAB_WIDTH = 6.0
CLIP_TAB_THICKNESS = 2.0
CLIP_TAB_LENGTH = 10.0
CHAMFER_DISTANCE = 1.0

body_radius = BODY_DIAMETER / 2
outer_radius = BARB_OUTER_DIAMETER / 2
barb_step = BARB_LENGTH / (NUM_BARBS * 2)
profile = [(0, 0), (body_radius, 0), (body_radius, BODY_LENGTH), (outer_radius, BODY_LENGTH + barb_step / 2), (body_radius, BODY_LENGTH + barb_step), (outer_radius, BODY_LENGTH + 5 * barb_step / 2), (body_radius, BODY_LENGTH + 3 * barb_step), (outer_radius, BODY_LENGTH + 9 * barb_step / 2), (body_radius, BODY_LENGTH + 5 * barb_step), (body_radius, BODY_LENGTH + BARB_LENGTH + GRIP_LENGTH), (0, BODY_LENGTH + BARB_LENGTH + GRIP_LENGTH)]
body = s3d.revolve("ParametricBody", profile)
s3d.transform(body, rx=-90)