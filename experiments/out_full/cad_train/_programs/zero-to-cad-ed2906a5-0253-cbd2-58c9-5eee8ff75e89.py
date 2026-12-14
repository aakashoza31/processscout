import sand3d as s3d
import math

OUTER_DIAMETER = 40.0
CHANNEL_LENGTH = 80.0
WALL_THICKNESS = 1.5
HOLE_DIAMETER = 3.0
HOLE_SPACING = 20.0
HOLE_OFFSET_FROM_END = 10.0
FILLET_RADIUS = 0.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0

APOTHEM = OUTER_DIAMETER * 0.433
OUTER_RADIUS = OUTER_DIAMETER / 2
INNER_APOTHEM = APOTHEM - WALL_THICKNESS
INNER_RADIUS = INNER_APOTHEM / math.cos(math.pi / 6)
RIB_LENGTH = CHANNEL_LENGTH - 2 * HOLE_OFFSET_FROM_END

channel = s3d.extrude("Channel", s3d.polygon(6, OUTER_DIAMETER), CHANNEL_LENGTH)
channel = s3d.at(channel, x=-30, z=1, rz=30)
inner = s3d.extrude("Inner", s3d.polygon(6, 2 * INNER_RADIUS), CHANNEL_LENGTH - 2 * WALL_THICKNESS)
inner = s3d.at(inner, x=-30, z=1 + WALL_THICKNESS, rz=30)
s3d.cut(channel, inner)

rib = s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, x=APOTHEM + RIB_LENGTH / 2 - 30, z=0)
s3d.join(channel, rib)

hole_frames = [s3d.Frame((APOTHEM - 30, 0, z), normal=(1, 0, 0), up=(0, 0, 1)) for z in (9.5, 29.5, 49.5, 69.5)]
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(channel, FILLET_RADIUS, edges="side", angle=50)
