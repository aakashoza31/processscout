import sand3d as s3d

WIDTH = 304.8
HEIGHT = 439.5
DEPTH = 25.4

profile = s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, HEIGHT), (-17.7, HEIGHT), (-WIDTH / 2, 304.8)])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)