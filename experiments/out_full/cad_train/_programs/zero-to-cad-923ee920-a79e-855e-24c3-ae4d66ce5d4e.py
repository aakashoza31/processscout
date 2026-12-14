import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_RADIUS = 30.0
FRAME_INNER_RADIUS = 25.0
FRAME_HEIGHT = 12.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_COUNT = 4
CHAMFER_SIZE = 0.5
STANDOFF_RADIUS = 2.0
STANDOFF_HEIGHT = 8.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
frame_profile = s3d.poly([(FRAME_OUTER_RADIUS, 0), s3d.arc(center=(0, 0), r=FRAME_OUTER_RADIUS, start=0, end=360), (FRAME_INNER_RADIUS, 0), s3d.arc(center=(0, 0), r=FRAME_INNER_RADIUS, start=360, end=0)])
frame = s3d.at(s3d.extrude("frame", frame_profile, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame)
slot_tool = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), FRAME_HEIGHT + BASE_THICKNESS + 2.0), z=-1.0)
s3d.cut(base, s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, FRAME_OUTER_RADIUS + SLOT_LENGTH / 2)))
post = s3d.extrude("post", s3d.circle(2 * STANDOFF_RADIUS), STANDOFF_HEIGHT - CHAMFER_SIZE)
post_tip = s3d.at(s3d.cone("post chamfer", 2 * STANDOFF_RADIUS, CHAMFER_SIZE, d2=2 * (STANDOFF_RADIUS - CHAMFER_SIZE)), z=STANDOFF_HEIGHT - CHAMFER_SIZE)
s3d.join(post, post_tip)
posts = s3d.at(post, on=[s3d.Frame((30.0, 20.0, 0)), s3d.Frame((-30.0, 20.0, 0)), s3d.Frame((30.0, -20.0, 0)), s3d.Frame((-30.0, -20.0, 0))])
s3d.join(base, posts)
