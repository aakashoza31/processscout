import sand3d as s3d

OUTER_WIDTH = 104.14
OUTER_HEIGHT = 95.758
WALL_THICKNESS = 3.175
OUTER_CORNER_RADIUS = 1.7272
DEPTH = 44.196
POST_RADIUS = 4.9022
HOLE_RADIUS = 1.7272
POST_PITCH_X = 75.057 - 29.083
POST_PITCH_Y = 89.535 - 6.223

body = s3d.extrude("Enclosure", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_CORNER_RADIUS), DEPTH)
inside = s3d.at(s3d.box("Interior opening", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, DEPTH + 4), z=-2)
s3d.cut(body, inside)
post_grid = s3d.grid(2, 2, POST_PITCH_X, POST_PITCH_Y)
# The two additional boss centres are asymmetric corner locations from the source, relative to the enclosure centre.
extra_post_frames = [s3d.Frame((-42.926, -42.926, 0)), s3d.Frame((42.926, 42.926, 0))]
post_frames = post_grid + extra_post_frames
bosses = s3d.at(s3d.cylinder("Screw boss", POST_RADIUS * 2, DEPTH), on=post_frames)
s3d.join(body, bosses)
s3d.hole(body, HOLE_RADIUS * 2, on=post_frames)