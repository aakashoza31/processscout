import sand3d as s3d

HALF_WIDTH = 101.6
HALF_HEIGHT = 73.025
INNER_HALF_WIDTH = 91.44
INNER_HALF_HEIGHT = 63.5
BOSS_RADIUS = 7.77
HOLE_RADIUS = 4.064
THICKNESS = 25.4

frame = s3d.extrude("frame", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), THICKNESS)
opening = s3d.extrude("opening", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_HEIGHT), THICKNESS + 2)
s3d.cut(frame, opening)
corner_frames = s3d.grid(3, 2, HALF_WIDTH, 2 * HALF_HEIGHT)
side_frames = s3d.grid(2, 1, 2 * HALF_WIDTH)
bosses = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, THICKNESS), on=corner_frames)
side_bosses = s3d.at(s3d.cylinder("side boss", 2 * BOSS_RADIUS, THICKNESS), on=side_frames)
s3d.join(frame, bosses, side_bosses)
s3d.hole(frame, 2 * HOLE_RADIUS, on=corner_frames)
s3d.hole(frame, 2 * HOLE_RADIUS, on=side_frames)