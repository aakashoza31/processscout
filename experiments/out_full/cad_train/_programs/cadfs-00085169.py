import sand3d as s3d

HALF_WIDTH = 31.75
HALF_HEIGHT = 19.05
ARC_RADIUS = 12.7
EXTRUSION_DEPTH = 25.4

profile = s3d.poly([
    (HALF_WIDTH, -HALF_HEIGHT),
    (-HALF_WIDTH, -HALF_HEIGHT),
    s3d.arc(center=(-HALF_WIDTH, HALF_HEIGHT), r=ARC_RADIUS, start=-90, end=0),
    (HALF_WIDTH, HALF_HEIGHT),
])
shape = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)