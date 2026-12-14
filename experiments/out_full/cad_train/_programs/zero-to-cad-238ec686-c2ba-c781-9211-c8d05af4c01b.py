import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 3.0
RIB_COUNT = 6
RIB_WIDTH = 5.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 2.0
BOSS_DIA = 20.0
BOSS_HEIGHT = 5.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_LENGTH = 30.0
VENT_SLOT_DEPTH = 2.5
CHAMFER_DIST = 1.5

cap = s3d.tube("cap", CAP_DIAMETER, CAP_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT)
rib_radius = CAP_DIAMETER / 2 - WALL_THICKNESS - RIB_THICKNESS / 2
ribs = s3d.at(s3d.extrude("interior rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS), on=s3d.ring(RIB_COUNT, rib_radius), z=CAP_HEIGHT / 2)
s3d.join(cap, ribs)
boss_straight_height = BOSS_HEIGHT - CHAMFER_DIST
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, boss_straight_height), z=CAP_HEIGHT)
taper = s3d.at(s3d.cone("boss chamfer", BOSS_DIA, CHAMFER_DIST, d2=BOSS_DIA - 2 * CHAMFER_DIST), z=CAP_HEIGHT + boss_straight_height)
s3d.join(boss, taper)
s3d.join(cap, boss)
vent = s3d.box("vent cutter", VENT_SLOT_DEPTH + 2 * WALL_THICKNESS, VENT_SLOT_DEPTH, VENT_SLOT_LENGTH)
vent = s3d.at(vent, x=CAP_DIAMETER / 2 - WALL_THICKNESS / 2, z=CAP_HEIGHT / 2 - VENT_SLOT_LENGTH / 2)
s3d.cut(cap, vent)