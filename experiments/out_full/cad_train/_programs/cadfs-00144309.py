import sand3d as s3d

LENGTH = 88.92
RIGHT_HEIGHT = 18.7
LEFT_HEIGHT = 5.39
DEPTH = 50.8

profile = s3d.poly([
    (-LENGTH / 2, -RIGHT_HEIGHT / 2),
    (LENGTH / 2, -RIGHT_HEIGHT / 2),
    (LENGTH / 2, RIGHT_HEIGHT / 2),
    (-LENGTH / 2, LEFT_HEIGHT - RIGHT_HEIGHT / 2),
])
s3d.extrude("ExtrudedProfile", profile, DEPTH)