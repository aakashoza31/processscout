import sand3d as s3d

WIDTH = 80.0
DEPTH = 40.0
BASE_THICKNESS = 6.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 4.0
RIB_SPACING = 6.0
RIB_EDGE_MARGIN = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
SNAP_WIDTH = 6.0
SNAP_THICKNESS = 2.5
SNAP_HEIGHT = 5.0
SNAP_OFFSET = 12.0
FILLET_RADIUS = 1.0

base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH), BASE_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="top")
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, DEPTH - 2 * RIB_EDGE_MARGIN, RIB_HEIGHT), on=s3d.grid(8, 1, RIB_WIDTH + RIB_SPACING).move(x=-1))
s3d.at(ribs, z=BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS + RIB_HEIGHT)
snaps = s3d.at(s3d.box("snap", SNAP_WIDTH, SNAP_THICKNESS, SNAP_HEIGHT), on=[s3d.Frame((-SNAP_OFFSET, 0, 0)), s3d.Frame((SNAP_OFFSET, 0, 0))], z=BASE_THICKNESS + RIB_HEIGHT + BOSS_HEIGHT)
s3d.join(base, ribs, boss, snaps)