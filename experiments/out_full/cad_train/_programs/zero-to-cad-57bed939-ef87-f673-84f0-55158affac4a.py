import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 30.0
HOUSING_LENGTH = 70.0
BLIND_BORE_LENGTH = 45.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_ANGLE_OFFSET = 40.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
wall_thickness = outer_radius - inner_radius
radial_offset = inner_radius + wall_thickness / 2
housing = s3d.revolve("Housing", s3d.poly([
    (0, BLIND_BORE_LENGTH),
    (inner_radius, BLIND_BORE_LENGTH),
    (inner_radius, FILLET_RADIUS),
    s3d.arc(center=(inner_radius + FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=270),
    (outer_radius, 0),
    (outer_radius, HOUSING_LENGTH - CHAMFER_DISTANCE),
    (outer_radius - CHAMFER_DISTANCE, HOUSING_LENGTH),
    (0, HOUSING_LENGTH),
]))
x_offset = 17.234
hole_y = 14.462
hole_frames = [
    s3d.Frame((x_offset, hole_y, MOUNT_HOLE_SPACING / 2)),
    s3d.Frame((x_offset, -hole_y, MOUNT_HOLE_SPACING / 2)),
    s3d.Frame((x_offset, hole_y, HOUSING_LENGTH - MOUNT_HOLE_SPACING / 2)),
    s3d.Frame((x_offset, -hole_y, HOUSING_LENGTH - MOUNT_HOLE_SPACING / 2)),
]
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=hole_frames)
