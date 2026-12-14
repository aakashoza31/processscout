import sand3d as s3d

DEPTH = 50.8

# Recentered rounded-profile sketch coordinates, rounded to 0.01 mm from the source outline.
profile = s3d.poly([
    (-42.41, 3.35),
    (-33.76, 17.90),
    s3d.arc(through=(-29.12, 22.45), to=(-22.84, 24.11)),
    (19.93, 24.11),
    s3d.arc(through=(25.34, 22.90), to=(29.72, 19.50)),
    (41.50, 5.24),
    s3d.arc(through=(44.35, -4.06), to=(39.80, -12.64)),
    (29.44, -21.20),
    s3d.arc(through=(25.65, -23.36), to=(21.35, -24.11)),
    (-24.29, -24.11),
    s3d.arc(through=(-29.55, -22.97), to=(-33.87, -19.75)),
    (-41.07, -11.49),
    s3d.arc(through=(-44.14, -4.29), to=(-43.83, 3.35)),
])
part = s3d.extrude("ExtrudedRoundedProfile", profile, DEPTH)
