import sand3d as s3d

OUTER_WIDTH = 80
OUTER_LENGTH = 100
OUTER_HEIGHT = 40
WALL_THICKNESS = 4
CHAMFER_DIST = 2
BOSS_DIAMETER = 20
BOSS_HEIGHT = 8
HOLE_DIAMETER = 6
HOLE_OFFSET = 15
HOLE_SPACING = 45
RIB_WIDTH = 20
RIB_LENGTH = 60
RIB_THICKNESS = 3

body = s3d.box("body", OUTER_WIDTH, OUTER_LENGTH, OUTER_HEIGHT)
s3d.chamfer(body, CHAMFER_DIST)
cavity = s3d.at(s3d.box("cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=OUTER_HEIGHT)
s3d.join(body, boss)
rib = s3d.at(s3d.box("top rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=OUTER_HEIGHT)
s3d.join(body, rib)
side_frames = s3d.grid(2, 1, HOLE_SPACING).move(z=OUTER_HEIGHT / 2).turn(ry=90)
s3d.hole(body, HOLE_DIAMETER, depth=WALL_THICKNESS + 2 * CHAMFER_DIST, on=side_frames)
s3d.hole(body, HOLE_DIAMETER, depth=WALL_THICKNESS + 2 * CHAMFER_DIST, on=side_frames.turn(ry=180))
end_frames = s3d.grid(2, 1, HOLE_SPACING).move(z=OUTER_HEIGHT / 2).turn(rx=90)
s3d.hole(body, HOLE_DIAMETER, depth=WALL_THICKNESS + 2 * CHAMFER_DIST, on=end_frames)
s3d.hole(body, HOLE_DIAMETER, depth=WALL_THICKNESS + 2 * CHAMFER_DIST, on=end_frames.turn(rx=180))