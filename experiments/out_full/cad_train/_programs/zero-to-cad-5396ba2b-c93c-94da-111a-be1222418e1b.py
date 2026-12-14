import sand3d as s3d
import math

HUB_RADIUS = 20.0
HUB_THICKNESS = 8.0
BLADE_LENGTH = 30.0
BLADE_THICKNESS_ROOT = 4.0
BLADE_THICKNESS_TIP = 2.0
BLADE_HEIGHT = HUB_THICKNESS
LEADING_EDGE_FILLET = 0.5
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 1.0
ROOT_OVERLAP = 0.5

# The outline uses small corner radii, retaining the tapered planform.
ROOT_X = HUB_RADIUS - ROOT_OVERLAP
TIP_X = ROOT_X + BLADE_LENGTH
hub = s3d.cylinder("Hub", 2 * HUB_RADIUS, HUB_THICKNESS)
# Two symmetric radial blades are included in a single union with the hub.
blade = s3d.extrude("Blade", s3d.poly([
    (ROOT_X, -BLADE_THICKNESS_ROOT / 2),
    (TIP_X, -BLADE_THICKNESS_TIP / 2),
    (TIP_X, BLADE_THICKNESS_TIP / 2),
    (ROOT_X, BLADE_THICKNESS_ROOT / 2),
], fillet=LEADING_EDGE_FILLET), BLADE_HEIGHT)
mirror_blade = s3d.transform(s3d.copy(blade), mirror="x")
s3d.join(hub, blade, mirror_blade)