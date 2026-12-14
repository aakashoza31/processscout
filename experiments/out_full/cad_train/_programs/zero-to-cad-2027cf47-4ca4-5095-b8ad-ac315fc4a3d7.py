import sand3d as s3d

ARM_LENGTH = 80.0
TRI_BASE = 30.0
BOSS_DIAMETER = 15.0
HOLE_DIAMETER = 8.0
MOUNT_HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 20.0

boss_radius = BOSS_DIAMETER / 2
hole_offset = boss_radius + TRI_BASE / 2
body = s3d.at(s3d.cone("lever_body", BOSS_DIAMETER + 2 * TRI_BASE, ARM_LENGTH, d2=BOSS_DIAMETER), z=0)
boss = s3d.at(s3d.cylinder("central_boss", BOSS_DIAMETER, ARM_LENGTH), z=-ARM_LENGTH / 2)
s3d.join(body, boss)
s3d.hole(body, HOLE_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(2, hole_offset, start=45, angle=-90))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=boss_radius + RIB_WIDTH / 2)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom")