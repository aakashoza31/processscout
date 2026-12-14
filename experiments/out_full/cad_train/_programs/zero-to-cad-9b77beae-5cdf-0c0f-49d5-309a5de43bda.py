import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 5.0
CENTRAL_HOLE_DIA = 20.0
FILLET_RADIUS = 1.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = CENTRAL_HOLE_DIA / 2
r = FILLET_RADIUS
h = THICKNESS
section = [
    (inner_radius + r, 0),
    (outer_radius - r, 0),
    (outer_radius, r),
    (outer_radius, h - r),
    (outer_radius - r, h),
    (inner_radius + r, h),
    (inner_radius, h - r),
    (inner_radius, r),
]
washer = s3d.revolve("FilletedWasher", section)