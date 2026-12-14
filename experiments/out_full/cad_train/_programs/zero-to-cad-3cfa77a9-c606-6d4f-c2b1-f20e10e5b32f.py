import sand3d as s3d

OUTER_DIAMETER = 70.0
INNER_DIAMETER = 24.0
SLEEVE_HEIGHT = 30.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 4.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
TOP_FILLET_RADIUS = 0.8
WEB_THICKNESS = 4.0
WEB_OVERLAP = 1.0
HOLE_DIAMETER = 5.0
HOLE_VERTICAL_SPACING = 5.0
HOLE_COUNT = 2

sleeve = s3d.tube("Part", OUTER_DIAMETER, INNER_DIAMETER, SLEEVE_HEIGHT)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(sleeve, boss)
web_width = INNER_DIAMETER / 2 - BOSS_DIAMETER / 2 + 2 * WEB_OVERLAP
center_x = BOSS_DIAMETER / 2 - WEB_OVERLAP + web_width / 2
web = s3d.at(s3d.box("web", web_width, WEB_THICKNESS, BOSS_HEIGHT), x=center_x)
s3d.join(sleeve, web)
groove = s3d.at(s3d.cylinder("groove cutter", OUTER_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH), z=(SLEEVE_HEIGHT - GROOVE_WIDTH) / 2)
s3d.cut(sleeve, groove)
s3d.fillet(sleeve, TOP_FILLET_RADIUS, edges="top")
hole_x = OUTER_DIAMETER / 2 - HOLE_DIAMETER / 2 - 0.5
hole_frames = [s3d.Frame((hole_x, 0, -HOLE_VERTICAL_SPACING), normal=(0, -1, 0)), s3d.Frame((hole_x, 0, HOLE_VERTICAL_SPACING), normal=(0, -1, 0))]
s3d.hole(sleeve, HOLE_DIAMETER, on=hole_frames, depth=SLEEVE_HEIGHT)
