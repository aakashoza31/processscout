import sand3d as s3d

BAR_LENGTH = 152.4
BAR_WIDTH = 76.2
BAR_HEIGHT = 76.2
EDGE_CHAMFER = 5.08
POST_RADIUS = 12.7
POST_DEPTH = 203.2
OVERLAP = 1.0

bar = s3d.box("ChamferedBar", BAR_LENGTH, BAR_WIDTH, BAR_HEIGHT)
s3d.chamfer(bar, EDGE_CHAMFER)
post = s3d.at(s3d.cylinder("UprightPost", POST_RADIUS * 2, POST_DEPTH), z=BAR_HEIGHT - OVERLAP)
s3d.join(bar, post)