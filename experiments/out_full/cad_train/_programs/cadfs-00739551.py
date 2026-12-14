import sand3d as s3d

P0_Y = -106.83
P0_Z = 47.81
P1_Y = -25.44
P1_Z = 0.0
P2_Y = 0.0
P2_Z = 27.88
P3_Y = -95.73
P3_Z = 66.82
HOLE_Y = -58.73
HOLE_Z = 34.97
HOLE_RADIUS = 8.05
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 82.042

part = s3d.extrude("Part", s3d.poly([
    (P0_Y - (P0_Y + P2_Y) / 2, P0_Z),
    (P1_Y - (P0_Y + P2_Y) / 2, P1_Z),
    (P2_Y - (P0_Y + P2_Y) / 2, P2_Z),
    (P3_Y - (P0_Y + P2_Y) / 2, P3_Z),
]), EXTRUSION_DEPTH, on=s3d.Frame((-EXTRUSION_DEPTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(part, HOLE_RADIUS * 2, on=s3d.Frame((0, HOLE_Y - (P0_Y + P2_Y) / 2, HOLE_Z), normal=(1, 0, 0), up=(0, 0, 1)))