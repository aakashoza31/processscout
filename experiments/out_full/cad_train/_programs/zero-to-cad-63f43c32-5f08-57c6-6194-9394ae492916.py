import sand3d as s3d
import math

OVERALL_DIAMETER = 80.0
HUB_RADIUS = 20.0
HUB_HEIGHT = 10.0
RECESS_DEPTH = 2.0
RECESS_RADIUS = 10.0
FLANGE_THICKNESS = 5.0
BLADE_OUTER_RADIUS = 38.0
BLADE_ROOT_RADIUS = HUB_RADIUS + 2.0
BLADE_THICKNESS = 4.0
BLADE_HEIGHT = 8.0
BLADE_CURVATURE = 5.0
BLADE_CHAMFER = 0.5
BLADE_COUNT = 5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_RADIUS = HUB_RADIUS - 5.0

hub = s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_HEIGHT)
flange = s3d.cylinder("Flange", BLADE_OUTER_RADIUS * 2, FLANGE_THICKNESS)
s3d.join(hub, flange)
s3d.pocket(hub, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=hub.face("top"))
s3d.hole(hub, MOUNT_HOLE_DIA, depth=HUB_HEIGHT, on=s3d.ring(3, MOUNT_HOLE_RADIUS))
arc_center = ((BLADE_OUTER_RADIUS + BLADE_CURVATURE)**2 - BLADE_OUTER_RADIUS**2 - (BLADE_THICKNESS / 2)**2) / (2 * BLADE_CURVATURE)
arc_radius = math.sqrt((BLADE_OUTER_RADIUS - arc_center)**2 + (BLADE_THICKNESS / 2)**2)
start_angle = math.degrees(math.atan2(-BLADE_THICKNESS / 2, BLADE_OUTER_RADIUS - arc_center))
end_angle = -start_angle
blade_profile = s3d.poly([(BLADE_ROOT_RADIUS, -BLADE_THICKNESS / 2), (BLADE_OUTER_RADIUS, -BLADE_THICKNESS / 2), s3d.arc(center=(arc_center, 0), r=arc_radius, start=start_angle, end=end_angle), (BLADE_ROOT_RADIUS, BLADE_THICKNESS / 2)], chamfer=BLADE_CHAMFER)
blade = s3d.extrude("Blade", blade_profile, BLADE_HEIGHT)
blades = s3d.at(blade, on=s3d.ring(BLADE_COUNT, 0))
s3d.join(hub, blades)