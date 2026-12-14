import sand3d as s3d

WIDTH = 76.2
HEIGHT = 141.82
DEPTH = 50.8

profile = s3d.poly([(-WIDTH / 2, 27.52), (-WIDTH / 2, HEIGHT), (WIDTH / 2, HEIGHT), (WIDTH / 2, 27.52), (0, 0)])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, z=0)