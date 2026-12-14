import sand3d as s3d

CAP_OUTER_RADIUS = 30.0
CAP_HEIGHT = 12.0
WALL_THICKNESS = 4.0
THREAD_DIAMETER = 6.0
THREAD_LENGTH = 8.0
FILLET_RADIUS = 0.9
MOUNT_HOLE_DIAMETER = 3.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 1.0
RIB_WIDTH = 4.0
BOSS_DIAMETER = 8.0
BOSS_HEIGHT = 3.0

body = s3d.cylinder("Cap", 2 * CAP_OUTER_RADIUS, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * (CAP_OUTER_RADIUS - WALL_THICKNESS), CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.hole(body, THREAD_DIAMETER, depth=THREAD_LENGTH, on=body.face("bottom"))
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, CAP_OUTER_RADIUS - 5.0))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(rib, x=CAP_OUTER_RADIUS - RIB_THICKNESS / 2, z=CAP_HEIGHT / 2)
s3d.join(body, ribs)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=CAP_HEIGHT)
s3d.join(body, boss)