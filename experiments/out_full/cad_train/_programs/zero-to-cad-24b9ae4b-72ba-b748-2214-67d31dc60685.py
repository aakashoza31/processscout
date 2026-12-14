import sand3d as s3d
import math

OUTER_RADIUS = 40.0
WALL_THICKNESS = 10.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
LENGTH = 80.0
FILLET_RADIUS = 2.0
HEX_RADIUS = 5.0
HOLE_DEPTH = WALL_THICKNESS + 2.0
PITCH = 20.0
HOLES_PER_TURN = 6
TURNS = LENGTH / PITCH
TOTAL_HOLES = int(TURNS * HOLES_PER_TURN)
MID_RADIUS = INNER_RADIUS + WALL_THICKNESS / 2.0

collar = s3d.revolve("Collar", [
    (OUTER_RADIUS, LENGTH),
    (OUTER_RADIUS, FILLET_RADIUS),
    (OUTER_RADIUS - FILLET_RADIUS, 0),
    (INNER_RADIUS + FILLET_RADIUS, 0),
    (INNER_RADIUS, FILLET_RADIUS),
    (INNER_RADIUS, LENGTH),
])

hex_tool = s3d.extrude("Hex cutter", s3d.polygon(6, HEX_RADIUS), 2 * HOLE_DEPTH)
frames = []
for index in range(TOTAL_HOLES):
    angle = (index % HOLES_PER_TURN) * 360 / HOLES_PER_TURN
    z_pos = index * PITCH / HOLES_PER_TURN
    frame = s3d.Frame((MID_RADIUS, 0, z_pos), normal=(1, 0, 0)).turn(rz=angle)
    frames.append(frame)
cutters = s3d.at(hex_tool, on=frames)
s3d.cut(collar, cutters)