import sand3d as s3d
L = 80
H = 30
T = 4
SH = 2
tray = s3d.extrude("Tray", s3d.rect(L, H), T)
s3d.pocket(tray, s3d.rect(L - 2 * SH, H - 2 * SH), depth=SH, on=tray.face("top"))