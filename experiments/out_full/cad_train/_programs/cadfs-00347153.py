import sand3d as s3d
BLADE_HALF_WIDTH = 108.9
BLADE_HALF_THICKNESS = 6.8
BLADE_LENGTH = 1710
GUARD_HALF_WIDTH = 142.01
GUARD_HALF_THICKNESS = 11.57
GUARD_DEPTH = 25
UPPER_ELLIPSE_MAJOR = 157.13
UPPER_ELLIPSE_MINOR = 29.95
UPPER_ELLIPSE_DEPTH = 50
LOWER_GUARD_HALF_WIDTH = 178.73
LOWER_GUARD_HALF_THICKNESS = 31.94
LOWER_GUARD_DEPTH = 25
HANDLE_MAJOR = 111.75
HANDLE_MINOR = 55.67
HANDLE_LENGTH = 550

blade_profile = s3d.poly([(-BLADE_HALF_WIDTH, 0), (BLADE_HALF_WIDTH, 0), (BLADE_HALF_WIDTH, BLADE_LENGTH * 0.88), s3d.arc(center=(0, BLADE_LENGTH * 0.88), r=BLADE_HALF_WIDTH, start=0, end=90), (-BLADE_HALF_WIDTH, BLADE_LENGTH * 0.88)])
blade = s3d.extrude("blade", blade_profile, 2 * BLADE_HALF_THICKNESS, both=True)
blade = s3d.transform(blade, y=0, z=650, rx=90)
guard = s3d.box("upper_guard", 2 * GUARD_HALF_WIDTH, GUARD_DEPTH, 2 * GUARD_HALF_THICKNESS)
guard = s3d.transform(guard, y=0, z=650 - GUARD_DEPTH / 2, rx=90)
s3d.join(blade, guard)
upper = s3d.extrude("upper_ellipse", s3d.ellipse(2 * UPPER_ELLIPSE_MAJOR, 2 * UPPER_ELLIPSE_MINOR), UPPER_ELLIPSE_DEPTH)
upper = s3d.transform(upper, y=0, z=650 - GUARD_DEPTH - UPPER_ELLIPSE_DEPTH, rx=0)
s3d.join(blade, upper)
lower = s3d.box("lower_guard", 2 * LOWER_GUARD_HALF_WIDTH, 2 * LOWER_GUARD_HALF_THICKNESS, LOWER_GUARD_DEPTH)
lower = s3d.transform(lower, y=0, z=650 - GUARD_DEPTH - UPPER_ELLIPSE_DEPTH - LOWER_GUARD_DEPTH / 2, rx=90)
s3d.join(blade, lower)
handle_top = 650 - GUARD_DEPTH - UPPER_ELLIPSE_DEPTH - LOWER_GUARD_DEPTH
handle = s3d.extrude("handle", s3d.ellipse(2 * HANDLE_MAJOR, 2 * HANDLE_MINOR), HANDLE_LENGTH)
handle = s3d.transform(handle, z=handle_top - HANDLE_LENGTH)
s3d.join(blade, handle)