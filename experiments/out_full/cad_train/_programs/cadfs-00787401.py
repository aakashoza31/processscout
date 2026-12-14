import sand3d as s3d

SIDE = 2700
THICKNESS = 90
HEIGHT = SIDE
POST_OFFSET = SIDE / 2 - THICKNESS / 2

bottom = s3d.box("bottom plate", SIDE, SIDE, THICKNESS)
top = s3d.at(s3d.box("top plate", SIDE, SIDE, THICKNESS), z=HEIGHT - THICKNESS)
post = s3d.box("corner post", THICKNESS, THICKNESS, HEIGHT)
posts = s3d.at(post, on=s3d.grid(2, 2, SIDE - THICKNESS, SIDE - THICKNESS), z=0)
s3d.join(bottom, top, posts)