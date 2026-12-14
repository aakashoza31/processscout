import sand3d as s3d

WIDTH = 20.0
HEIGHT = 20.0
EXTRUSION_DEPTH = 3.0
INNER_X = 10.55
INNER_Y = 3.27

profile = s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2), (INNER_X - WIDTH / 2, HEIGHT / 2), (INNER_X - WIDTH / 2, INNER_Y - HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)