import sand3d as s3d
import math

HOPPER_HEIGHT = 80.0
HOPPER_BASE_RADIUS = 30.0
HOPPER_TOP_RADIUS = 45.0
WALL_THICKNESS = 2.5
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8
CHANNEL_WIDTH = 15.0
CHANNEL_ANGLE_DEG = 12.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0

outer_base_radius = HOPPER_BASE_RADIUS + WALL_THICKNESS
outer_top_radius = HOPPER_TOP_RADIUS + WALL_THICKNESS
slope = (outer_top_radius - outer_base_radius) / (HOPPER_HEIGHT - RIB_HEIGHT)
normal_offset = WALL_THICKNESS * math.sqrt(1 + slope * slope)
inner_bottom_z = WALL_THICKNESS
inner_top_z = HOPPER_HEIGHT - WALL_THICKNESS
cutter_height = HOPPER_HEIGHT * 0.6
cutter_length = HOPPER_HEIGHT * 2

hopper = s3d.revolve("Hopper", [
    (0, 0),
    (outer_base_radius - FILLET_RADIUS, 0),
    (outer_base_radius - FILLET_RADIUS * 0.293, FILLET_RADIUS * 0.293),
    (outer_base_radius + slope * FILLET_RADIUS, FILLET_RADIUS),
    (outer_top_radius, HOPPER_HEIGHT - RIB_HEIGHT),
    (outer_top_radius + RIB_THICKNESS, HOPPER_HEIGHT - RIB_HEIGHT),
    (outer_top_radius + RIB_THICKNESS, HOPPER_HEIGHT - CHAMFER_DISTANCE),
    (outer_top_radius + RIB_THICKNESS - CHAMFER_DISTANCE, HOPPER_HEIGHT),
    (0, HOPPER_HEIGHT),
])
cavity = s3d.revolve("HopperCavity", [
    (0, inner_bottom_z),
    (outer_base_radius + slope * inner_bottom_z - normal_offset, inner_bottom_z),
    (outer_base_radius + slope * (HOPPER_HEIGHT - RIB_HEIGHT) - normal_offset, HOPPER_HEIGHT - RIB_HEIGHT),
    (outer_top_radius - WALL_THICKNESS, HOPPER_HEIGHT - RIB_HEIGHT),
    (outer_top_radius - WALL_THICKNESS, inner_top_z),
    (0, inner_top_z),
])
s3d.cut(hopper, cavity)
channel = s3d.extrude("ChannelCutter", s3d.rect(CHANNEL_WIDTH, cutter_length), cutter_height, both=True)
channel = s3d.at(channel, x=HOPPER_BASE_RADIUS + CHANNEL_WIDTH / 2, z=cutter_height / 2, ry=CHANNEL_ANGLE_DEG)
s3d.cut(hopper, channel)