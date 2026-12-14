import sand3d as s3d
import math

OUTER_RADIUS = 45.0
INNER_RADIUS = 20.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 8.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 0.8
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_RADIUS = 3.0
MOUNT_OFFSET = (INNER_RADIUS + OUTER_RADIUS) / 2.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 3.0

plate = s3d.extrude("Part", s3d.circle(OUTER_RADIUS * 2), PLATE_THICKNESS)
s3d.hole(plate, INNER_RADIUS * 2)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
groove = s3d.at(s3d.cylinder("Groove cutter", (OUTER_RADIUS - GROOVE_WIDTH) * 2, GROOVE_DEPTH), z=PLATE_THICKNESS - GROOVE_DEPTH)
s3d.cut(plate, groove)
s3d.hole(plate, MOUNT_HOLE_RADIUS * 2, on=s3d.ring(4, MOUNT_OFFSET))
RIB_LENGTH = OUTER_RADIUS - INNER_RADIUS - 2
RIB_CENTER = INNER_RADIUS + 1
rib_x = s3d.at(s3d.box("Radial rib X", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), x=RIB_CENTER, z=PLATE_THICKNESS - RIB_HEIGHT)
rib_y = s3d.at(s3d.box("Radial rib Y", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT), y=RIB_CENTER, z=PLATE_THICKNESS - RIB_HEIGHT)
s3d.join(plate, rib_x, rib_y)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=30)