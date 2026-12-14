import sand3d as s3d

OUTER_RADIUS = 17.5
RECESS_RADIUS = 14.5
BASE_THICKNESS = 4.0
RECESS_DEPTH = 1.0
HUB_RADIUS = 5.89
HUB_HEIGHT = 0.5
HUB_CAP_RADIUS = 2.62
HUB_CAP_HEIGHT = 1.25
BOLT_CIRCLE_RADIUS = 10.0
BOLT_HOLE_RADIUS = 3.66
BOLT_COUNT = 8
REAR_BOSS_RADIUS = 3.0
REAR_BOSS_LENGTH = 9.0
REAR_BORE_RADIUS = 1.525
REAR_BORE_DEPTH = 8.5

part = s3d.cylinder("part", OUTER_RADIUS * 2, BASE_THICKNESS)
recess = s3d.cylinder("recess tool", RECESS_RADIUS * 2, RECESS_DEPTH)
s3d.at(recess, z=BASE_THICKNESS - RECESS_DEPTH)
s3d.cut(part, recess)
hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
s3d.at(hub, z=BASE_THICKNESS - RECESS_DEPTH)
s3d.join(part, hub)
cap = s3d.cylinder("hub cap", HUB_CAP_RADIUS * 2, HUB_CAP_HEIGHT)
s3d.at(cap, z=BASE_THICKNESS - RECESS_DEPTH + HUB_HEIGHT)
s3d.join(part, cap)
s3d.hole(part, BOLT_HOLE_RADIUS * 2, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_RADIUS), depth=BASE_THICKNESS + HUB_HEIGHT + HUB_CAP_HEIGHT + 2.0)
rear_boss = s3d.cylinder("rear boss", REAR_BOSS_RADIUS * 2, REAR_BOSS_LENGTH)
s3d.at(rear_boss, z=-REAR_BOSS_LENGTH)
s3d.join(part, rear_boss)
rear_bore = s3d.cylinder("rear bore", REAR_BORE_RADIUS * 2, REAR_BORE_DEPTH)
s3d.at(rear_bore, z=-REAR_BOSS_LENGTH)
s3d.cut(part, rear_bore)
s3d.at(part, z=REAR_BOSS_LENGTH)