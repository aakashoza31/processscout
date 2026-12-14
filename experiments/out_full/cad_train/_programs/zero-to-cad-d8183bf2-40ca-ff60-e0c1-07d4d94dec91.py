import sand3d as s3d
import math
HUB_RADIUS = 20.0
HUB_THICKNESS = 10.0
VANE_OUTER_RADIUS = 45.0
VANE_INNER_RADIUS = HUB_RADIUS
VANE_AXIAL_LENGTH = 15.0
VANE_SPAN_ANGLE = 30.0
SLOT_WIDTH = 2.0
SLOT_DEPTH = 8.0
NUMBER_OF_SLOTS = 5
SLOT_MARGIN_ANGLE = 5.0
MOUNT_HOLE_DIAMETER = 5.0
RIM_THICKNESS = 2.0
RIM_HEIGHT = 2.0
RIB_THICKNESS = 1.5
RIB_HEIGHT = VANE_AXIAL_LENGTH * 0.6

def make_vane():
    profile = s3d.poly([
        (VANE_INNER_RADIUS * math.cos(math.radians(-VANE_SPAN_ANGLE / 2)), VANE_INNER_RADIUS * math.sin(math.radians(-VANE_SPAN_ANGLE / 2))),
        (VANE_OUTER_RADIUS * math.cos(math.radians(-VANE_SPAN_ANGLE / 2)), VANE_OUTER_RADIUS * math.sin(math.radians(-VANE_SPAN_ANGLE / 2))),
        s3d.arc((0, 0), VANE_OUTER_RADIUS, start=-VANE_SPAN_ANGLE / 2, end=VANE_SPAN_ANGLE / 2),
        (VANE_INNER_RADIUS * math.cos(math.radians(VANE_SPAN_ANGLE / 2)), VANE_INNER_RADIUS * math.sin(math.radians(VANE_SPAN_ANGLE / 2))),
    ])
    return s3d.extrude("vane", profile, VANE_AXIAL_LENGTH, on=s3d.Frame((0, 0, HUB_THICKNESS)))

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_THICKNESS)
vane = make_vane()
s3d.join(hub, vane)
slots = s3d.box("slot", SLOT_DEPTH, SLOT_WIDTH, VANE_AXIAL_LENGTH)
slots = s3d.at(slots, z=HUB_THICKNESS)
s3d.cut(hub, s3d.at(slots, on=s3d.ring(NUMBER_OF_SLOTS, VANE_OUTER_RADIUS - SLOT_DEPTH / 2, start=-VANE_SPAN_ANGLE / 2 + SLOT_MARGIN_ANGLE, angle=VANE_SPAN_ANGLE - 2 * SLOT_MARGIN_ANGLE)))
s3d.hole(hub, MOUNT_HOLE_DIAMETER)
rim = s3d.tube("rim", VANE_OUTER_RADIUS * 2, (VANE_OUTER_RADIUS - RIM_THICKNESS) * 2, RIM_HEIGHT)
rim = s3d.at(rim, z=HUB_THICKNESS + VANE_AXIAL_LENGTH)
s3d.join(hub, rim)
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, VANE_AXIAL_LENGTH)
rib = s3d.at(rib, x=VANE_INNER_RADIUS + RIB_THICKNESS / 2, y=RIB_HEIGHT / 2, z=HUB_THICKNESS)
s3d.join(hub, rib)