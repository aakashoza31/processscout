import sand3d as s3d
L = 80.0
W = 40.0
H = 15.0
tri_h = 5.0
wall_thick = 4.0
chan_w = 12.0
chan_d = 8.0
rib_h = 3.0
rib_w = 4.0
rib_spacing = 10.0
cham = 0.5
base = s3d.extrude("Part", s3d.poly([(-L / 2, -W / 2), (L / 2, -W / 2), (L / 2, W / 2 - tri_h), (0, W / 2), (-L / 2, W / 2 - tri_h)]), H)
channel = s3d.at(s3d.box("Channel", L - 2 * wall_thick, chan_w, H + chan_d), z=-chan_d / 2)
base = s3d.cut(base, channel)
ribs = s3d.at(s3d.box("Rib", rib_w, rib_h, rib_h), on=s3d.grid(7, 2, rib_spacing, chan_w + rib_w).move(x=-1, z=H))
base = s3d.join(base, ribs)
s3d.chamfer(base, cham, edges="bottom", angle=45)