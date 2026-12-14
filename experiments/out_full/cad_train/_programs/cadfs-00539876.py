import sand3d as s3d

WIDTH = 111.125
HEIGHT = 98.425
X_LEG = 53.975
Y_LEG = 28.575
DEPTH = 25.4

profile = s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (-WIDTH / 2 + X_LEG, HEIGHT / 2), (-WIDTH / 2 + X_LEG, HEIGHT / 2 - Y_LEG), (-WIDTH / 2, HEIGHT / 2 - Y_LEG)])
part = s3d.extrude("ExtrudedLProfile", profile, DEPTH)
