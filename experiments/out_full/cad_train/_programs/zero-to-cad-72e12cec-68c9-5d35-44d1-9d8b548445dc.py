import sand3d as s3d

W = 10
H = 10
T = 2
CHAM = 0.3

plate = s3d.box("plate", W, H, T)
s3d.chamfer(plate, CHAM, edges="all")