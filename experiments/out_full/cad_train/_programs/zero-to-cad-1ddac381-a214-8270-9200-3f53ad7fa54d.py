import sand3d as s3d
import math

HUB_RADIUS = 30
HUB_LENGTH = 20
SHOULDER_RADIUS = 40
WALL_THICKNESS = 3
FILLET_RADIUS = 1.0
SET_SCREW_DIAMETER = 4
SET_SCREW_HEAD_DIAMETER = 7
SET_SCREW_HEAD_DEPTH = 2
SET_SCREW_HEAD_ANGLE = 82
SET_SCREW_CLEARANCE = 0.5
COOLING_CHANNEL_RADIUS = 2
COOLING_CHANNEL_COUNT = 4

inner_radius = HUB_RADIUS - WALL_THICKNESS
channel_offset = inner_radius - COOLING_CHANNEL_RADIUS - 0.5
set_screw_position_radius = SHOULDER_RADIUS - SET_SCREW_HEAD_DIAMETER / 2 - SET_SCREW_CLEARANCE
cutter_extra_depth = WALL_THICKNESS + SET_SCREW_HEAD_DEPTH
axial_cutter_length = HUB_LENGTH + 2 * cutter_extra_depth
radial_cutter_length = SHOULDER_RADIUS + cutter_extra_depth
countersink_depth = ((SET_SCREW_HEAD_DIAMETER - SET_SCREW_DIAMETER) / 2 / math.tan(math.radians(SET_SCREW_HEAD_ANGLE / 2)))

hub = s3d.extrude("Hub", s3d.circle(SHOULDER_RADIUS * 2), HUB_LENGTH, both=True)
hub = s3d.at(hub, rx=90, z=SHOULDER_RADIUS)
frames = [s3d.Frame((channel_offset, 0, SHOULDER_RADIUS), normal=(0, 1, 0)), s3d.Frame((0, 0, SHOULDER_RADIUS + channel_offset), normal=(0, 1, 0)), s3d.Frame((-channel_offset, 0, SHOULDER_RADIUS), normal=(0, 1, 0)), s3d.Frame((0, 0, SHOULDER_RADIUS - channel_offset), normal=(0, 1, 0))]
s3d.hole(hub, COOLING_CHANNEL_RADIUS * 2, depth=axial_cutter_length, on=frames)
shank = s3d.cylinder("Set screw shank tool", SET_SCREW_DIAMETER, radial_cutter_length)
shank = s3d.at(shank, x=set_screw_position_radius, y=HUB_LENGTH / 2, z=SHOULDER_RADIUS, ry=90)
s3d.cut(hub, shank)
sink = s3d.cone("Countersink tool", SET_SCREW_HEAD_DIAMETER, countersink_depth, d2=SET_SCREW_DIAMETER)
sink = s3d.at(sink, x=SHOULDER_RADIUS - countersink_depth / 2, y=HUB_LENGTH / 2, z=SHOULDER_RADIUS, ry=90)
s3d.cut(hub, sink)
s3d.fillet(hub, FILLET_RADIUS, edges="top bottom")