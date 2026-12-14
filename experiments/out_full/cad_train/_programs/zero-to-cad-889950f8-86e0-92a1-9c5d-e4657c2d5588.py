import sand3d as s3d
WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 20.0
TOP_CHAMFER = 2.0
RIB_THICKNESS = 5.0
RIB_LENGTH = 40.0
body = s3d.at(s3d.box("Body", WIDTH, DEPTH, HEIGHT), x=1.25, y=-8.75)
s3d.chamfer(body, TOP_CHAMFER, edges="top")
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_LENGTH, HEIGHT), x=-38.75, y=18.75)
s3d.join(body, rib)