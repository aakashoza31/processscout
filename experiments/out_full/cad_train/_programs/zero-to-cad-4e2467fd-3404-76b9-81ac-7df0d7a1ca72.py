import sand3d as s3d
import math

OUTER_FLAT_WIDTH = 60
NUT_THICKNESS = 15
WALL_THICKNESS = 2
BEARING_SEAT_RADIUS = 15
BEARING_SEAT_DEPTH = 8
AXLE_HOLE_DIAMETER = 10
COUNTERBORE_DIAMETER = 18
COUNTERBORE_DEPTH = 4
EDGE_CHAMFER = 1
RECESS_CHAMFER = 0.5
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_RADIUS = 25
SLOT_WIDTH = 2
SLOT_LENGTH = NUT_THICKNESS * 0.6
SLOT_DEPTH = NUT_THICKNESS / 2
HEX_VERTEX_DIAMETER = OUTER_FLAT_WIDTH / math.cos(math.radians(30))
INNER_RADIUS = (OUTER_FLAT_WIDTH / 2 - WALL_THICKNESS) / math.cos(math.radians(30))
HEX_FRAME = s3d.Frame().turn(rz=30)
body = s3d.extrude("nut shell", s3d.polygon(6, HEX_VERTEX_DIAMETER), NUT_THICKNESS, on=HEX_FRAME)
s3d.chamfer(body, EDGE_CHAMFER, edges="side")
cavity = s3d.extrude("internal cavity", s3d.polygon(6, INNER_RADIUS * 2), NUT_THICKNESS - 2 * WALL_THICKNESS, on=HEX_FRAME)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, BEARING_SEAT_RADIUS * 2, depth=BEARING_SEAT_DEPTH, on=s3d.Frame((0, 0, NUT_THICKNESS)))
s3d.hole(body, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=s3d.Frame((0, 0, NUT_THICKNESS)))
s3d.chamfer(body, RECESS_CHAMFER, edges="top", angle=30)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(6, MOUNT_HOLE_RADIUS))
slots = s3d.extrude("radial slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + WALL_THICKNESS)
slots = s3d.at(slots, z=NUT_THICKNESS - SLOT_DEPTH)
s3d.cut(body, s3d.at(slots, on=s3d.ring(6, OUTER_FLAT_WIDTH / 2 - WALL_THICKNESS / 2, start=90)))