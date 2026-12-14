import sand3d as s3d
import math

TRI_BASE = 80.0
TRI_HEIGHT = 60.0
TRI_LENGTH = 90.0
WALL_THICKNESS = 3.0
CHANNEL_WIDTH = 20.0
CHANNEL_HEIGHT = 15.0
CHANNEL_OFFSET = 10.0
CHUTE_WIDTH = 30.0
CHUTE_DEPTH = 20.0
CHUTE_LENGTH = 30.0
CHUTE_CHAMFER = 0.5
RIB_WIDTH = 10.0
RIB_HEIGHT = 5.0
RIB_SPACING = 20.0

outer_profile = s3d.poly([(-TRI_BASE / 2, -TRI_HEIGHT / 2), (TRI_BASE / 2, -TRI_HEIGHT / 2), (0, TRI_HEIGHT / 2)])
outer = s3d.extrude("Triangular channel", outer_profile, 2 * TRI_LENGTH)

side_length = math.sqrt((TRI_BASE / 2) ** 2 + TRI_HEIGHT ** 2)
inner_half_base = ((TRI_HEIGHT * TRI_BASE / 2 - WALL_THICKNESS * side_length) - (TRI_BASE / 2) * WALL_THICKNESS) / TRI_HEIGHT
inner_apex_y = (TRI_HEIGHT * TRI_BASE / 2 - WALL_THICKNESS * side_length) / (TRI_BASE / 2)
inner_profile = s3d.poly([(-inner_half_base, WALL_THICKNESS - TRI_HEIGHT / 2), (inner_half_base, WALL_THICKNESS - TRI_HEIGHT / 2), (0, inner_apex_y - TRI_HEIGHT / 2)])
inner = s3d.extrude("Hollow cavity", inner_profile, 2 * TRI_LENGTH - 2 * WALL_THICKNESS, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.cut(outer, inner)

side_tangent = (-TRI_BASE / 2 / side_length, TRI_HEIGHT / side_length)
side_normal = (TRI_HEIGHT / side_length, TRI_BASE / 2 / side_length)
side_center = (TRI_BASE / 4, TRI_HEIGHT / 2)
channel_center = (side_center[0] + side_tangent[0] * CHANNEL_OFFSET - side_normal[0] * (TRI_LENGTH + 2 * WALL_THICKNESS) / 2, side_center[1] + side_tangent[1] * CHANNEL_OFFSET - side_normal[1] * (TRI_LENGTH + 2 * WALL_THICKNESS) / 2 - TRI_HEIGHT / 2)
channel_cutter = s3d.box("Channel cutter", CHANNEL_WIDTH, TRI_LENGTH + 2 * WALL_THICKNESS, CHANNEL_HEIGHT)
channel_cutter = s3d.at(channel_cutter, x=channel_center[0], y=channel_center[1], z=TRI_LENGTH, rz=math.degrees(math.atan2(side_normal[1], side_normal[0]) - math.pi / 2))
s3d.cut(outer, channel_cutter)

chute_cutter = s3d.box("Chute cutter", CHUTE_WIDTH, CHUTE_DEPTH, CHUTE_LENGTH + WALL_THICKNESS)
chute_cutter = s3d.at(chute_cutter, x=0, y=0, z=(CHUTE_LENGTH + WALL_THICKNESS) / 2)
s3d.cut(outer, chute_cutter)
s3d.chamfer(outer, CHUTE_CHAMFER, angle=30)

rib_cutter_depth = WALL_THICKNESS + 1
rib_cutter = s3d.box("Rib slot cutter", RIB_WIDTH, RIB_HEIGHT, rib_cutter_depth)
rib_frames = [s3d.Frame((x, 0, 2 * TRI_LENGTH - rib_cutter_depth / 2)) for x in (-32, -12, 8, 28)]
rib_cutters = s3d.at(rib_cutter, on=rib_frames)
s3d.cut(outer, rib_cutters)