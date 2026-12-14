import sand3d as s3d
import math

MODULE = 2.0
NUM_TEETH = 20
ADDENDUM = 1.0
HUB_DIAMETER = 30.0
HUB_HEIGHT = 20.0
KEY_WIDTH = 5.0
KEY_HEIGHT = 8.0
KEY_LENGTH = HUB_HEIGHT
CHAMFER = 0.5
OVERLAP = 0.2

hub_radius = HUB_DIAMETER / 2.0
recess_radius = hub_radius * 0.5
recess_depth = HUB_HEIGHT * 0.4
tooth_thickness = math.pi * MODULE / 2.0
tooth_radial_width = ADDENDUM + OVERLAP
tooth_center_radius = hub_radius + (ADDENDUM - OVERLAP) / 2.0

hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT)
s3d.chamfer(hub, CHAMFER, edges="top")
s3d.pocket(hub, s3d.circle(recess_radius * 2), depth=recess_depth, on=hub.face("top"))
tooth = s3d.box("tooth", tooth_radial_width, tooth_thickness, HUB_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, tooth_center_radius), z=0, rz=0)
s3d.join(hub, teeth)
keyway = s3d.box("keyway", KEY_WIDTH, KEY_LENGTH, KEY_HEIGHT)
s3d.cut(hub, s3d.at(keyway, x=hub_radius - KEY_WIDTH / 2.0, y=-KEY_LENGTH / 2.0, z=(HUB_HEIGHT - KEY_HEIGHT) / 2.0))