import sand3d as s3d

HALF_W = 40
HALF_H = 10
NOTCH_DEPTH = 5
NOTCH_HALF_HEIGHT = 2
EXTRUSION_LENGTH = 20

profile = s3d.poly([
    (-HALF_W, -HALF_H),
    (HALF_W - NOTCH_DEPTH, -HALF_H),
    (HALF_W - NOTCH_DEPTH, -NOTCH_HALF_HEIGHT),
    (HALF_W, -NOTCH_HALF_HEIGHT),
    (HALF_W, NOTCH_HALF_HEIGHT),
    (HALF_W - NOTCH_DEPTH, NOTCH_HALF_HEIGHT),
    (HALF_W - NOTCH_DEPTH, HALF_H),
    (-HALF_W, HALF_H),
])
profile_solid = s3d.extrude("Profile", profile, EXTRUSION_LENGTH)