import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
COVER_HEIGHT = 20.0
VENT_RADIUS = 3.0
VENT_OFFSET = 2.0
VENT_SPACING_ANGLE = 30.0
TAB_THICKNESS = 5.0
TAB_WIDTH = 15.0
TAB_HEIGHT = 10.0
CHAMFER_SIZE = 1.0
BOSS_OFFSET = INNER_RADIUS - 0.5
BOSS_RADIUS = 2.0
BOSS_HEIGHT = 5.0

cover = s3d.cylinder("Cover", 2 * OUTER_RADIUS, COVER_HEIGHT)
s3d.hole(cover, 2 * INNER_RADIUS)
s3d.hole(cover, 2 * VENT_RADIUS, on=s3d.ring(12, INNER_RADIUS + VENT_OFFSET + VENT_RADIUS))
tab = s3d.box("Mounting tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT)
tab = s3d.at(tab, x=OUTER_RADIUS - TAB_THICKNESS / 2, z=0)
s3d.chamfer(tab, CHAMFER_SIZE)
s3d.join(cover, tab)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, x=BOSS_OFFSET, z=0)
s3d.join(cover, boss)