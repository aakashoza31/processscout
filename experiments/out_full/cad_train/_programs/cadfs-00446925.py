import sand3d as s3d

BASE_WIDTH = 55.0
BASE_DEPTH = 40.0
BASE_THICKNESS = 0.8
HUB_RADIUS = 17.0
HUB_HEIGHT = 10.0
HUB_X = -0.0581
HUB_Y = 0.0589
HUB_SIDES = 8
HUB_ANGLE = 22.5
POST_RADIUS = 3.75
POST_HEIGHT = 8.0
FIN_LENGTH = 12.9
FIN_THICKNESS = 3.0
FIN_HEIGHT = 10.0
FIN_CENTER_RADIUS = 13.5
FIN_COUNT = 4
FIN_ANGLE_OFFSET = 22.5
POST_Y = 10.06

base = s3d.box("parametric_part", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
hub = s3d.at(s3d.extrude("hub", s3d.polygon(HUB_SIDES, HUB_RADIUS * 2), HUB_HEIGHT), x=HUB_X, y=HUB_Y, z=BASE_THICKNESS, rz=HUB_ANGLE)
ribs = s3d.at(s3d.box("rib", FIN_LENGTH, FIN_THICKNESS, FIN_HEIGHT), on=s3d.ring(FIN_COUNT, FIN_CENTER_RADIUS, start=FIN_ANGLE_OFFSET).move(x=HUB_X, y=HUB_Y), z=BASE_THICKNESS)
# Symmetric mounting-post centres, rounded to hundredths of a millimetre.
POST_X_CENTRES = [-22.61, 22.49]
posts = [s3d.at(s3d.cylinder("post", POST_RADIUS * 2, POST_HEIGHT), x=x, y=POST_Y, z=BASE_THICKNESS) for x in POST_X_CENTRES]
s3d.join(base, hub, ribs, posts)
s3d.fillet(base, 0.12)