import sand3d as s3d

BASE_RADIUS = 12.7
DEPTH = 19.05
P0_R = 8.95
P0_Z = 0.0
P1_R = 8.83
P1_Z = 3.19
P2_R = 10.37
P2_Z = 14.42
P3_R = 12.69
P3_Z = 19.12
START_DR_DZ = -8.21 / -12.28
END_DR_DZ = 1.02 / -10.52
INTERIOR_DR_DZ_1 = (P2_R - P0_R) / (P2_Z - P0_Z)
INTERIOR_DR_DZ_2 = (P3_R - P1_R) / (P3_Z - P1_Z)

profile = s3d.poly([
    (0, P0_Z),
    (P0_R, P0_Z),
    s3d.spline(
        [(P0_R, P0_Z), (P1_R, P1_Z), (P2_R, P2_Z), (12.698, DEPTH)],
        tangents=((START_DR_DZ, 1), (END_DR_DZ, 1)),
    ),
    (0, DEPTH),
])
solid = s3d.revolve("revolved_extruded_solid", profile)
