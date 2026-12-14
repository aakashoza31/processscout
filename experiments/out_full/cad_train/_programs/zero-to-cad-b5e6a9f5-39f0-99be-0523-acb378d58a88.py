import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
HUB_THICKNESS = 20.0
BORE_DIAMETER = 20.0
KEYSEAT_WIDTH = 12.0
KEYSEAT_DEPTH = 5.0
OUTER_FILLET = 2.0

outer_radius = OUTER_DIAMETER / 2
bore_radius = BORE_DIAMETER / 2
keyseat_radius = bore_radius + KEYSEAT_WIDTH
arc_half_height = HUB_THICKNESS / 2
arc_center_radius = outer_radius - math.sqrt(outer_radius * outer_radius - arc_half_height * arc_half_height)
arc_angle = math.degrees(math.asin(arc_half_height / outer_radius))

hub = s3d.revolve("hub", [
    (bore_radius, 0),
    (bore_radius, HUB_THICKNESS - KEYSEAT_DEPTH),
    (keyseat_radius, HUB_THICKNESS - KEYSEAT_DEPTH),
    (keyseat_radius, HUB_THICKNESS),
    (outer_radius, HUB_THICKNESS),
    s3d.arc(center=(arc_center_radius, arc_half_height), r=outer_radius, start=arc_angle, end=-arc_angle),
    (bore_radius, 0),
])
s3d.chamfer(hub, OUTER_FILLET, angle=30)
