import sand3d as s3d
OUTER_RADIUS = 42.8
RIM_INNER_RADIUS = 41.8
BASE_DEPTH = 5.0
RIM_DEPTH = 0.9
FILLET_RADIUS = 1.0
OPENING_ANGLE = 48.0

base = s3d.cylinder("base", 2 * OUTER_RADIUS, BASE_DEPTH)
rim_profile = s3d.poly([
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=-156, end=156),
    (RIM_INNER_RADIUS * -0.914, RIM_INNER_RADIUS * 0.407),
    s3d.arc(center=(0, 0), r=RIM_INNER_RADIUS, start=156, end=-156),
])
rim = s3d.extrude("rim", rim_profile, RIM_DEPTH + FILLET_RADIUS / 2, on=base.face("top"))
s3d.soften(base, FILLET_RADIUS, angle=35)
s3d.soften(rim, FILLET_RADIUS, angle=35)
