import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_THICKNESS = 6.0
MOUNT_HOLE_DIA = 8.0
CHAMFER_DIST = 2.0
BOSS_DIA = 20.0
BOSS_HEIGHT = 5.0
VENT_DIA = 2.0
VENT_PITCH = 15.0
VENT_COUNT = 8
INNER_DISC_DIA = 40.0
INNER_DISC_THICK = 1.0

cap = s3d.dome("Cap", CAP_DIAMETER, CAP_DIAMETER / 2)
inner = s3d.dome("Interior", CAP_DIAMETER - 2 * CAP_THICKNESS, (CAP_DIAMETER - 2 * CAP_THICKNESS) / 2)
s3d.cut(cap, inner)
floor = s3d.cylinder("Bottom wall", CAP_DIAMETER, CAP_THICKNESS)
s3d.join(cap, floor)

boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=CAP_DIAMETER / 2 - BOSS_HEIGHT / 2)
s3d.join(cap, boss)
disc = s3d.at(s3d.cylinder("Internal disc", INNER_DISC_DIA, INNER_DISC_THICK), z=CAP_THICKNESS / 2)
s3d.join(cap, disc)

s3d.hole(cap, MOUNT_HOLE_DIA)
s3d.hole(cap, MOUNT_HOLE_DIA + 2 * CHAMFER_DIST, depth=CHAMFER_DIST)
s3d.hole(cap, VENT_DIA, on=s3d.grid(VENT_COUNT, 1, VENT_PITCH))