import sand3d as s3d
OUTER_RADIUS = 67.53
BASE_HEIGHT = 25.4
SHELL_THICKNESS = 12.7
INNER_RADIUS = OUTER_RADIUS - SHELL_THICKNESS
FLOOR_HEIGHT = SHELL_THICKNESS
BOSS_X = 12.42
BOSS_Y = 19.51
BOSS_RADIUS = 19.05
BOSS_HEIGHT = 12.7
PIPE_X = -26.01
PIPE_Y = 21.48
PIPE_OUTER_RADIUS = 11.71
PIPE_WALL = 2.54
PIPE_INNER_RADIUS = PIPE_OUTER_RADIUS - PIPE_WALL
PIPE_HEIGHT = 38.1
RIB_HEIGHT = 5.08
BEVEL_WIDTH = 1.23
body = s3d.cylinder("dish", OUTER_RADIUS * 2, BASE_HEIGHT)
s3d.pocket(body, s3d.circle(INNER_RADIUS * 2), depth=BASE_HEIGHT - FLOOR_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=BOSS_X, y=BOSS_Y, z=FLOOR_HEIGHT)
s3d.join(body, boss)
# Six rib rectangles, with their source outline bounds rounded to 0.01 mm.
RIB_BOUNDS = [(-40.20, -42.86, -34.18, -7.09), (-31.53, -29.17, -40.60, -4.93), (-37.25, -34.09, -39.02, -7.29), (-23.65, -21.68, -44.93, -2.96), (-16.95, -13.79, -49.46, -2.56), (-9.66, -7.69, -49.86, -3.35)]
for x0, x1, y0, y1 in RIB_BOUNDS:
    rib = s3d.extrude("rib", s3d.rect(abs(x1-x0), abs(y1-y0)), RIB_HEIGHT)
    rib = s3d.at(rib, x=(x0+x1)/2, y=(y0+y1)/2, z=FLOOR_HEIGHT)
    s3d.join(body, rib)
pipe = s3d.at(s3d.cylinder("pipe", PIPE_OUTER_RADIUS*2, PIPE_HEIGHT), x=PIPE_X, y=PIPE_Y, z=FLOOR_HEIGHT)
s3d.join(body, pipe)
s3d.hole(body, PIPE_INNER_RADIUS*2, on=(PIPE_X, PIPE_Y), depth=BASE_HEIGHT+PIPE_HEIGHT)
s3d.soften(body, BEVEL_WIDTH, angle=35)