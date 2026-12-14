import sand3d as s3d
L = 80.0
H = 40.0
W = 30.0
tf = 4.0
t = 2.5
chamfer_dist = 1.0
hole_dia = 5.0
hole_offset = 10.0
profile = s3d.poly([(0, -H / 2 + tf), (W / 2 - t / 2, -H / 2 + tf), (W / 2 - t / 2, -H / 2), (W / 2 - chamfer_dist, -H / 2), (W / 2, -H / 2 + chamfer_dist), (W / 2, H / 2 - chamfer_dist), (W / 2 - chamfer_dist, H / 2), (W / 2 - t / 2, H / 2), (W / 2 - t / 2, H / 2 - tf), (0, H / 2 - tf), (-W / 2 + t / 2, H / 2 - tf), (-W / 2 + t / 2, H / 2), (-W / 2 + chamfer_dist, H / 2), (-W / 2, H / 2 - chamfer_dist), (-W / 2, -H / 2 + chamfer_dist), (-W / 2 + chamfer_dist, -H / 2), (-W / 2 + t / 2, -H / 2), (-W / 2 + t / 2, -H / 2 + tf)])
part = s3d.extrude("Part", profile, L)
s3d.hole(part, hole_dia, depth=W + 2 * chamfer_dist, on=[s3d.Frame((0, H / 2 - tf / 2, L / 2), normal=(1, 0, 0)), s3d.Frame((0, -H / 2 + tf / 2, L / 2), normal=(1, 0, 0))])