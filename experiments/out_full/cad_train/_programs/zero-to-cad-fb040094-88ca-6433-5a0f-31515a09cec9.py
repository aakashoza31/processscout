import sand3d as s3d

L = 80
W = 60
tab_len = 15
tab_wid = 20
thick = 5

plate = s3d.extrude("Part", s3d.poly([(-L / 2, -W / 2), (L / 2, -W / 2), (L / 2, -W / 2 + tab_wid), (L / 2 + tab_len, -W / 2 + tab_wid), (L / 2 + tab_len, -W / 2 + tab_wid + tab_len), (L / 2, -W / 2 + tab_wid + tab_len), (L / 2, W / 2), (-L / 2, W / 2)]), thick)