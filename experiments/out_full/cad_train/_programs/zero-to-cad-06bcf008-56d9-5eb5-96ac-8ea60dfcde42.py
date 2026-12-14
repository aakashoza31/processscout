import sand3d as s3d
import math

BASE_CIRCLE_DIAMETER = 30.0
TOP_OCTAGON_SIDE = 20.0
LOFT_HEIGHT = 60.0
WALL_THICKNESS = 4.0
INTERMEDIATE_STEPS = 4

base_radius = BASE_CIRCLE_DIAMETER / 2
outer_octagon_radius = TOP_OCTAGON_SIDE / (2 * math.sin(math.pi / 8))
step_z = LOFT_HEIGHT / (INTERMEDIATE_STEPS + 1)
sections = [
    s3d.at(s3d.circle(2 * base_radius), z=0),
    s3d.at(s3d.circle(2 * (base_radius + (outer_octagon_radius - base_radius) / 5)), z=12),
    s3d.at(s3d.circle(2 * (base_radius + 2 * (outer_octagon_radius - base_radius) / 5)), z=36),
    s3d.at(s3d.circle(2 * (base_radius + 3 * (outer_octagon_radius - base_radius) / 5)), z=72),
    s3d.at(s3d.circle(2 * (base_radius + 4 * (outer_octagon_radius - base_radius) / 5)), z=120),
    s3d.at(s3d.polygon(8, 2 * outer_octagon_radius), z=180),
]
loft = s3d.loft("Loft", *sections)