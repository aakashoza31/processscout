import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 5.0
PLATE_THICKNESS = 8.0
POCKET_DIAMETER = 12.0
POCKET_DEPTH = 4.0
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_OFFSET = OUTER_DIAMETER / 2.0 - 10.0
RIB_WIDTH = PLATE_THICKNESS * 0.8
RIB_HEIGHT = OUTER_DIAMETER * 0.1
RIB_THICKNESS = PLATE_THICKNESS * 0.2
BOSS_RATIO = 0.5

plate = s3d.extrude("Plate", s3d.polygon(6, OUTER_DIAMETER), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")
s3d.hole(plate, INNER_DIAMETER)
s3d.pocket(plate, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=plate.face("top"))
boss = s3d.cylinder("Boss", POCKET_DIAMETER * BOSS_RATIO, POCKET_DEPTH)
s3d.at(boss, z=0)
s3d.join(plate, boss)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_OFFSET))
rib1 = s3d.box("Rib 1", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
rib2 = s3d.box("Rib 2", RIB_HEIGHT, RIB_WIDTH, RIB_THICKNESS)
s3d.at(rib1, z=-RIB_THICKNESS)
s3d.at(rib2, z=-RIB_THICKNESS)
s3d.join(plate, rib1, rib2)