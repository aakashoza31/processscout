import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
HEIGHT = 60.0
WALL_THICKNESS = 5.0
CAVITY_DIAMETER = 30.0
CAVITY_DEPTH = 30.0
BASE_FILLET_RADIUS = 4.0
RIM_CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_RADIUS = 25.0
MOUNT_HOLE_COUNT = 4
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
RIB_OUTER_OFFSET = 3.0
RIB_HEIGHT = 10.0

OUTER_RADIUS = OUTER_DIAMETER / 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS

housing = s3d.cylinder("Housing", OUTER_DIAMETER, HEIGHT)
s3d.cut(housing, s3d.at(s3d.cylinder("Shell cavity", INNER_RADIUS * 2, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
s3d.cut(housing, s3d.at(s3d.cylinder("Bearing cavity", CAVITY_DIAMETER, CAVITY_DEPTH), z=HEIGHT - CAVITY_DEPTH))
s3d.chamfer(housing, RIM_CHAMFER_DISTANCE, edges="top", angle=30)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
boss = s3d.at(s3d.cylinder("Bottom boss", BOSS_DIAMETER, BOSS_HEIGHT), z=WALL_THICKNESS)
s3d.join(housing, boss)
rib = s3d.cylinder("Rib outer", OUTER_DIAMETER + 2 * RIB_OUTER_OFFSET, RIB_HEIGHT)
s3d.cut(rib, s3d.cylinder("Rib inner", OUTER_DIAMETER - 2 * RIB_OUTER_OFFSET, RIB_HEIGHT))
rib = s3d.at(rib, z=HEIGHT)
s3d.join(housing, rib)
s3d.fillet(housing, BASE_FILLET_RADIUS, edges="bottom")