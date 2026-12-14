import sand3d as s3d

BODY_WIDTH = 20.0
BODY_HEIGHT = 130.0
BODY_DEPTH = 58.0
ARCH_RADIUS = 8.0
ARCH_CENTER_Y = 0.0
ARCH_CENTER_Z = 20.0
ARCH_CUT_DEPTH = 25.0
POST_RADIUS = 4.5
POST_HEIGHT = 10.0
POST_X = BODY_WIDTH / 2.0

body = s3d.box("Body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
arch_profile = s3d.poly([
    (ARCH_CENTER_Y - ARCH_RADIUS, 0),
    (ARCH_CENTER_Y + ARCH_RADIUS, 0),
    (ARCH_CENTER_Y + ARCH_RADIUS, ARCH_CENTER_Z),
    s3d.arc(center=(ARCH_CENTER_Y, ARCH_CENTER_Z), r=ARCH_RADIUS, start=0, end=180),
])
arch_plane = s3d.Frame(origin=(-15, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
arch_tool = s3d.extrude("Arch cutter", arch_profile, ARCH_CUT_DEPTH, on=arch_plane)
s3d.cut(body, arch_tool)

def add_post(y):
    post = s3d.at(s3d.cylinder("Post", POST_RADIUS * 2, POST_HEIGHT), x=POST_X - BODY_WIDTH / 2, y=y, z=BODY_DEPTH)
    s3d.join(body, post)

add_post(55.0)
add_post(-55.0)