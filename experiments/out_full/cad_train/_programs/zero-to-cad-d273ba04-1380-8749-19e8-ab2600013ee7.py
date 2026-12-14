import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
RING_THICKNESS = 12.0
NUM_TEETH = 20
CHAMFER_DISTANCE = 0.5
TOOTH_WIDTH_FACTOR = 0.6
outer_radius = OUTER_DIAMETER / 2
root_radius = INNER_DIAMETER / 2
pitch_angle = 2 * math.pi / NUM_TEETH
half_tooth_width = root_radius * pitch_angle * TOOTH_WIDTH_FACTOR / 2
arc_center_x = (outer_radius**2 + half_tooth_width**2 - (outer_radius + 0.4)**2) / (2 * (outer_radius - (outer_radius + 0.4)))
arc_radius = math.hypot(outer_radius - arc_center_x, half_tooth_width)
start_angle = math.degrees(math.atan2(-half_tooth_width, outer_radius - arc_center_x))
end_angle = math.degrees(math.atan2(half_tooth_width, outer_radius - arc_center_x))
profile = s3d.poly([(root_radius, -half_tooth_width), (outer_radius, -half_tooth_width), s3d.arc(center=(arc_center_x, 0), r=arc_radius, start=start_angle, end=end_angle), (root_radius, half_tooth_width)])
gear = s3d.cylinder("Gear", OUTER_DIAMETER, RING_THICKNESS)
cutter = s3d.extrude("slot", profile, RING_THICKNESS * 1.2, both=True)
s3d.cut(gear, s3d.at(cutter, on=s3d.ring(NUM_TEETH, 0, start=0, angle=360)))
s3d.chamfer(gear, CHAMFER_DISTANCE, edges="bottom")