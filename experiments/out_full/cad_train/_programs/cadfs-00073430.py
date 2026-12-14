import sand3d as s3d

LENGTH = 279
HALF_WIDTH = 64.5
BODY_DEPTH = 60
BOSS_X = 266
BOSS_Y = 32
BOSS_OUTER_RADIUS = 9.5
BOSS_INNER_RADIUS = 6
BOSS_HEIGHT = 5.5
PANEL_X0 = 13.5
PANEL_X1 = 248.5
PANEL_HALF_HEIGHT = 47.5
POCKET_DEPTH = 5
HOLE_RADIUS = 2
HOLE_X_POSITIONS = (18.5, 123.5, 138.5, 243.5)
HOLE_Y = 52.5

body = s3d.box("Main body", LENGTH, 2 * HALF_WIDTH, BODY_DEPTH)
boss_frames = [s3d.Frame((BOSS_X - LENGTH / 2, y, BODY_DEPTH)) for y in (BOSS_Y, -BOSS_Y)]
bosses = s3d.at(s3d.tube("Annular boss", 2 * BOSS_OUTER_RADIUS, 2 * BOSS_INNER_RADIUS, BOSS_HEIGHT), on=boss_frames)
s3d.join(body, bosses)

panel_width = PANEL_X1 - PANEL_X0
panel_center_x = (PANEL_X0 + PANEL_X1) / 2 - LENGTH / 2
panel = s3d.rect(panel_width, 2 * PANEL_HALF_HEIGHT)
s3d.pocket(body, panel, depth=POCKET_DEPTH, on=body.face("top").move(x=panel_center_x))
s3d.pocket(body, panel, depth=POCKET_DEPTH, on=body.face("bottom").move(x=panel_center_x))

hole_points = [(x - LENGTH / 2, y) for x in HOLE_X_POSITIONS for y in (HOLE_Y, -HOLE_Y)]
s3d.hole(body, 2 * HOLE_RADIUS, on=hole_points)
boss_hole_points = [(BOSS_X - LENGTH / 2, y) for y in (BOSS_Y, -BOSS_Y)]
s3d.hole(body, 2 * BOSS_INNER_RADIUS, on=boss_hole_points)