import sand3d as s3d
import math

OUTER_RADIUS = 30
GEAR_WIDTH = 20
BORE_DIAMETER = 10
BORE_FILLET = 1
OUTER_FILLET = 0.5
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_RADIUS = 25
KEYWAY_WIDTH = 4
KEYWAY_DEPTH = 8
RELIEF_WIDTH = 12
RELIEF_HEIGHT = 5
RELIEF_DEPTH = 6

part = s3d.cylinder("Part", OUTER_RADIUS * 2, GEAR_WIDTH)
s3d.hole(part, BORE_DIAMETER, depth=GEAR_WIDTH)
s3d.fillet(part, BORE_FILLET, edges="hole.rim")
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=(MOUNT_HOLE_RADIUS, 0), depth=GEAR_WIDTH)
keyway = s3d.box("keyway", KEYWAY_WIDTH, GEAR_WIDTH, KEYWAY_DEPTH)
s3d.at(keyway, z=0)
s3d.cut(part, keyway)
relief = s3d.box("relief", RELIEF_WIDTH, RELIEF_HEIGHT, RELIEF_DEPTH)
s3d.at(relief, z=GEAR_WIDTH - RELIEF_DEPTH)
s3d.cut(part, relief)
s3d.chamfer(part, OUTER_FILLET, angle=30)