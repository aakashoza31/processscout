import sand3d as s3d
import math

HUB_RADIUS = 20.0
IMPELLER_THICKNESS = 8.0
BLADE_TIP_RADIUS = 48.0
BLADE_HEIGHT = 6.0
BLADE_ROOT_FILLET = 1.5
BLADE_TIP_CHAMFER = 2.0
BLADE_COUNT = 5
HUB_HOLE_DIAMETER = 4.0
HUB_HOLE_OFFSET = 12.0
ROOT_OVERLAP = 0.5

hub = s3d.cylinder("Impeller", HUB_RADIUS * 2, IMPELLER_THICKNESS)
root_x = HUB_RADIUS - ROOT_OVERLAP
arc_start_x = BLADE_TIP_RADIUS - root_x - BLADE_ROOT_FILLET
arc_cx = (BLADE_TIP_RADIUS**2 - arc_start_x**2 - BLADE_HEIGHT**2 / 4) / (2 * (BLADE_TIP_RADIUS - arc_start_x))
arc_r = BLADE_TIP_RADIUS - arc_cx
blade_outline = s3d.poly([(root_x, 0), (arc_start_x, 0), s3d.arc(center=(arc_cx, BLADE_HEIGHT / 2), r=arc_r, start=math.degrees(math.atan2(-BLADE_HEIGHT / 2, arc_start_x - arc_cx)), end=math.degrees(math.atan2(BLADE_HEIGHT / 2, BLADE_TIP_RADIUS - arc_cx))), (root_x, BLADE_HEIGHT)])
blade = s3d.at(s3d.extrude("blade", blade_outline, IMPELLER_THICKNESS), z=4)
blades = s3d.at(blade, on=s3d.ring(BLADE_COUNT, 0))
s3d.join(hub, blades)
hub = s3d.at(hub, z=4)
s3d.hole(hub, HUB_HOLE_DIAMETER, on=s3d.grid(2, 2, HUB_HOLE_OFFSET, HUB_HOLE_OFFSET))