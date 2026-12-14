import sand3d as s3d

WIDTH = 457.2
PROFILE_HEIGHT = 6.35
END_OFFSET = 4.76
EXTRUSION_DEPTH = 152.4

profile = s3d.poly([
    (-WIDTH / 2, -PROFILE_HEIGHT / 2),
    (WIDTH / 2, -PROFILE_HEIGHT / 2),
    (WIDTH / 2 - END_OFFSET, PROFILE_HEIGHT / 2),
    (0, PROFILE_HEIGHT / 2),
    (-WIDTH / 2 + END_OFFSET, PROFILE_HEIGHT / 2),
])
shape = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)