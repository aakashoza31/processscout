import sand3d as s3d
OUTER_DIAMETER = 90.0
COVER_THICKNESS = 5.0
WALL_THICKNESS = 2.0
GROOVE_WIDTH = 1.0
GROOVE_DEPTH = 0.8
HOLE_DIAMETER = 8.0
HOLE_CENTER_ANGLE = 45.0
CENTER_BOSS_DIAMETER = 12.0
CENTER_BOSS_HEIGHT = 4.0
base = s3d.cylinder("Cover", OUTER_DIAMETER, COVER_THICKNESS)
groove = s3d.at(s3d.tube("Groove", OUTER_DIAMETER, OUTER_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH), z=COVER_THICKNESS - GROOVE_WIDTH)
s3d.cut(base, groove)
hole_tool = s3d.at(s3d.cylinder("Radial clearance tool", HOLE_DIAMETER, COVER_THICKNESS + 2), x=28.638, y=28.638, z=COVER_THICKNESS / 2, ry=90, rz=HOLE_CENTER_ANGLE)
s3d.cut(base, hole_tool)
boss = s3d.at(s3d.cylinder("Center boss", CENTER_BOSS_DIAMETER, CENTER_BOSS_HEIGHT), z=COVER_THICKNESS)
s3d.join(base, boss)