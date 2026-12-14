import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
CHANNEL_LENGTH = 120.0
WALL_THICKNESS = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 30.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 90.0
HOLE_RADIUS_FROM_CENTER = 25.0
CHAMFER_DISTANCE = 0.8
RIB_THICKNESS = 3.0
RIB_WIDTH = 10.0

inner_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS / math.cos(math.pi / 6)
tube = s3d.extrude("tube", s3d.polygon(6, OUTER_DIAMETER), CHANNEL_LENGTH)
cavity = s3d.at(s3d.extrude("cavity", s3d.polygon(6, 2 * inner_radius), CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(tube, cavity)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(tube, boss)
rib_offset = WALL_THICKNESS / 2
rib1_center_x = -OUTER_DIAMETER / 2 - RIB_THICKNESS / 2 + rib_offset
rib2_center_x = OUTER_DIAMETER / 2 + RIB_THICKNESS / 2 - rib_offset
rib1 = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, CHANNEL_LENGTH), x=rib1_center_x, z=-CHANNEL_LENGTH / 2)
rib2 = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, CHANNEL_LENGTH), x=rib2_center_x, z=-CHANNEL_LENGTH / 2)
s3d.join(tube, rib1, rib2)
s3d.hole(tube, HOLE_DIAMETER, on=s3d.ring(4, HOLE_RADIUS_FROM_CENTER).move(z=CHANNEL_LENGTH))
s3d.hole(tube, HOLE_DIAMETER, cbore=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=s3d.ring(4, HOLE_RADIUS_FROM_CENTER).move(z=CHANNEL_LENGTH))
s3d.chamfer(tube, CHAMFER_DISTANCE, angle=30)
