import sand3d as s3d
L = 80.0
H = 60.0
W = 80.0
t = 10.0
r = 3.0
profile = s3d.poly([(0, H/2), (t/2, H/2), (t/2, H/2-t), (W/2, H/2-t), (W/2, H/2-2*t), (t/2, H/2-2*t), (t/2, -H/2+2*t), (W/2, -H/2+2*t), (W/2, -H/2+t), (t/2, -H/2+t), (t/2, -H/2), (0, -H/2), (-t/2, -H/2), (-t/2, -H/2+t), (-W/2, -H/2+t), (-W/2, -H/2+2*t), (-t/2, -H/2+2*t), (-t/2, H/2-2*t), (-W/2, H/2-2*t), (-W/2, H/2-t), (-t/2, H/2-t), (-t/2, H/2)])
part = s3d.extrude("Part", profile, L)
s3d.fillet(part, r, edges="side")
s3d.transform(part, x=0, y=L/2, z=H/2, rx=90)
