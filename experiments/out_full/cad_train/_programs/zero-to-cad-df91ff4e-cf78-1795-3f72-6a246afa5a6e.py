import sand3d as s3d
OUTER_RADIUS = 45
HUB_RADIUS = 20
BORE_RADIUS = 12
TOTAL_THICKNESS = 12
VENT_SLOT_WIDTH = 5
VENT_SLOT_HEIGHT = 8
VENT_PATTERN_COUNT = 12
FILLET_RADIUS = 2

radius_diff = OUTER_RADIUS - HUB_RADIUS
slot_center_radius = HUB_RADIUS + radius_diff / 2
radial_length = radius_diff - 2
part = s3d.cylinder("Part", 2 * OUTER_RADIUS, TOTAL_THICKNESS)
s3d.hole(part, 2 * BORE_RADIUS)
s3d.hole(part, radial_length, on=(slot_center_radius, 0))