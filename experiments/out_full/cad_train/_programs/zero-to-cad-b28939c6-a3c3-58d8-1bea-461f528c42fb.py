import sand3d as s3d
X_WIDTH = 20
Y_DEPTH = 20
Z_HEIGHT = 10
CHAMFER_SIZE = 2

profile = s3d.poly([(-Z_HEIGHT, -Y_DEPTH / 2 + CHAMFER_SIZE), (-Z_HEIGHT, Y_DEPTH / 2 - CHAMFER_SIZE), (-(Z_HEIGHT - CHAMFER_SIZE), Y_DEPTH / 2), (0, Y_DEPTH / 2), (0, -Y_DEPTH / 2), (-(Z_HEIGHT - CHAMFER_SIZE), -Y_DEPTH / 2)])
body = s3d.extrude("ChamferedBox", profile, X_WIDTH)
s3d.transform(body, x=-X_WIDTH / 2, ry=90)