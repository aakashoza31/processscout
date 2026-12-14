import sand3d as s3d

OUTER_DIAMETER = 80.0
COVER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
RIB_DIAMETER = 4.0
SNAP_TAB_THICKNESS = 1.5
SNAP_TAB_WIDTH = 10.0
SNAP_TAB_HEIGHT = 5.0
RIB_OVERLAP = 0.7
BOSS_RADIAL_OVERLAP = 0.5
BOSS_Z_PENETRATION = 0.3
SNAP_TAB_PENETRATION = 0.3

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
boss_offset = inner_radius - BOSS_DIAMETER / 2 + BOSS_RADIAL_OVERLAP
rib_radius = inner_radius - RIB_DIAMETER / 2 + RIB_OVERLAP
rib_height = COVER_HEIGHT - 2 * WALL_THICKNESS
boss_z = WALL_THICKNESS - BOSS_Z_PENETRATION + BOSS_HEIGHT / 2
rib_z = WALL_THICKNESS
tab_center_x = outer_radius + SNAP_TAB_THICKNESS / 2 - SNAP_TAB_PENETRATION
tab_z = COVER_HEIGHT - SNAP_TAB_HEIGHT

cover = s3d.cylinder("cover", OUTER_DIAMETER, COVER_HEIGHT)
s3d.pocket(cover, s3d.circle(OUTER_DIAMETER - 2 * WALL_THICKNESS), depth=COVER_HEIGHT / 2, on=cover.face("bottom"))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_offset, z=boss_z)
ribs = s3d.at(s3d.cylinder("rib", RIB_DIAMETER, rib_height), on=s3d.ring(4, rib_radius), z=rib_z)
tab = s3d.at(s3d.box("snap tab", SNAP_TAB_THICKNESS, SNAP_TAB_WIDTH, SNAP_TAB_HEIGHT), x=tab_center_x, z=tab_z)
s3d.join(cover, boss, ribs, tab)
s3d.transform(cover, x=-0.625)