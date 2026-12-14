import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
HEIGHT = 30.0
SHELL_THICKNESS = 3.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
FILLET_RADIUS = 2.0
SENSOR_HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 6.0
COUNTERSINK_ANGLE = 82.0
SENSOR_OFFSET = 20.0
RIB_COUNT = 4
RIB_SPACING = 12.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_LENGTH = 25.0

body = s3d.fillet(s3d.cylinder("body", OUTER_DIAMETER, HEIGHT), FILLET_RADIUS)
boss = s3d.fillet(s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=HEIGHT), FILLET_RADIUS)
s3d.join(body, boss)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT + SHELL_THICKNESS / 10), z=HEIGHT - SHELL_THICKNESS / 10)
frames = s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - RIB_SPACING)
ribs = [s3d.at(s3d.copy(rib), on=frame, rz=-angle) for frame, angle in zip(frames, (0, 90, 180, 270))]
s3d.join(body, ribs)
s3d.hole(body, SENSOR_HOLE_DIAMETER, on=[(SENSOR_OFFSET, 0), (-SENSOR_OFFSET, 0)], csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))