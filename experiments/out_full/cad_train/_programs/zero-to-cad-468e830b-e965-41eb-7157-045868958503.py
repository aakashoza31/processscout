import sand3d as s3d
import math
OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
WALL_THICKNESS = 2.0
LENGTH = 20.0
BEARING_OUTER_RADIUS = 12.0
BEARING_WIDTH = 10.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 6
MOUNT_HOLE_RADIUS = 25.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 2.0
SLOT_DEPTH = 4.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 5.0
RIB_COUNT = 4
body = s3d.extrude("retainer", s3d.circle(OUTER_RADIUS * 2), LENGTH)
s3d.hole(body, INNER_RADIUS * 2)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
slot_radius = OUTER_RADIUS - WALL_THICKNESS / 2
slots = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_DEPTH), LENGTH + WALL_THICKNESS * 2)
slot_frames = [s3d.Frame((slot_radius, 0, 0)), s3d.Frame((0, slot_radius, 0)), s3d.Frame((-slot_radius, 0, 0)), s3d.Frame((0, -slot_radius, 0))]
s3d.cut(body, s3d.at(slots, on=slot_frames, z=-WALL_THICKNESS))
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
ribs = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT)
s3d.join(body, s3d.at(ribs, on=s3d.ring(RIB_COUNT, OUTER_RADIUS - WALL_THICKNESS - RIB_WIDTH / 2), z=LENGTH))