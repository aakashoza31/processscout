import sand3d as s3d
L = 80
W = 30
H = 10
WT = 0.8
tray = s3d.box("Tray", L, W, H)
cavity = s3d.at(s3d.box("Cavity", L - 2 * WT, W - 2 * WT, H - WT), z=WT)
s3d.cut(tray, cavity)