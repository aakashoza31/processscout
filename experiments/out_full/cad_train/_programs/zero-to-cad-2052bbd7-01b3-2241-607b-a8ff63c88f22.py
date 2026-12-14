import sand3d as s3d

OUTER_DIA = 80
COVER_THK = 10
SHELL_THK = 2
GROOVE_W = 4
GROOVE_D = 1
GROOVE_CNT = 12
LOGO_BASE_R = 20
LOGO_CREST_R = 25
LOGO_HT = 2
CHAMFER_SZ = 0.5
VENT_HOLE_D = 2
VENT_ROWS = 4
VENT_COLS = 4
VENT_MARGIN = 10

INNER_RADIUS = OUTER_DIA / 2 - SHELL_THK
BOSS_RADIUS = INNER_RADIUS + 1
BOSS_H = SHELL_THK
HOLE_SPACING = (OUTER_DIA - 2 * VENT_MARGIN) / (VENT_COLS - 1)
CUTTER_EXTRA = SHELL_THK + LOGO_HT
GROOVE_RADIUS = OUTER_DIA / 2 - GROOVE_W / 2

cover = s3d.cylinder("Cover", OUTER_DIA, COVER_THK)
cavity = s3d.at(s3d.cylinder("Cover cavity", INNER_RADIUS * 2, COVER_THK - 2 * SHELL_THK), z=SHELL_THK)
s3d.cut(cover, cavity)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_H), z=SHELL_THK)
s3d.join(cover, boss)

groove = s3d.at(s3d.box("Groove cutter", GROOVE_W, GROOVE_D, GROOVE_D), z=COVER_THK - GROOVE_D / 2)
grooves = s3d.at(groove, on=s3d.ring(GROOVE_CNT, GROOVE_RADIUS))
s3d.cut(cover, grooves)

logo_profile = [(LOGO_BASE_R, 0), (LOGO_CREST_R, LOGO_HT / 2), (LOGO_CREST_R, LOGO_HT), (LOGO_BASE_R, LOGO_HT)]
logo = s3d.at(s3d.revolve("Logo", logo_profile), z=COVER_THK - LOGO_HT / 2)
s3d.join(cover, logo)

s3d.hole(cover, VENT_HOLE_D, depth=COVER_THK + LOGO_HT + CUTTER_EXTRA, on=s3d.grid(VENT_COLS, VENT_ROWS, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(cover, CHAMFER_SZ, edges="top", angle=30)