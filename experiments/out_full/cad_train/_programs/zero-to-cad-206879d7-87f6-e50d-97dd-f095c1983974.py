import sand3d as s3d

BODY_LENGTH = 80.0
BODY_WIDTH = 50.0
BODY_HEIGHT = 20.0
WALL_THICKNESS = 3.0
CORNER_RADIUS = 5.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 4.0
CLIP_WALL = 2.0
CLIP_ARM_HEIGHT = 8.0
CLIP_INNER_RADIUS = 6.0
CLIP_OUTER_RADIUS = 14.0
SET_SCREW_DIA = 4.0
COUNTERSINK_DIA = 8.0
SET_SCREW_DEPTH = 6.0

body = s3d.extrude("body", s3d.rect(BODY_LENGTH, BODY_WIDTH, r=CORNER_RADIUS), BODY_HEIGHT)
cavity = s3d.at(s3d.box("cavity", BODY_LENGTH - 2 * WALL_THICKNESS, BODY_WIDTH - 2 * WALL_THICKNESS, BODY_HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, cavity)
clip_profile = s3d.poly([s3d.arc(r=CLIP_OUTER_RADIUS, start=210, end=330), s3d.arc(r=CLIP_INNER_RADIUS, start=330, end=210)])
clip = s3d.extrude("clip", clip_profile, CLIP_ARM_HEIGHT)
clip = s3d.at(clip, y=-BODY_WIDTH / 2 + WALL_THICKNESS / 2, z=BODY_HEIGHT / 2 - CLIP_ARM_HEIGHT / 2)
s3d.join(body, clip)
hole_length = WALL_THICKNESS + SET_SCREW_DEPTH
s3d.hole(body, SET_SCREW_DIA, depth=hole_length, on=s3d.Frame((BODY_LENGTH / 2 - hole_length / 2, 0, BODY_HEIGHT / 2), (1, 0, 0), (0, 0, 1)))