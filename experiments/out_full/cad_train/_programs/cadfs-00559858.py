import sand3d as s3d

BODY_D = 49.9
BODY_H = 55
WALL = 2
HANDLE_OUT = 40.55
HANDLE_DEPTH = 5

body = s3d.extrude("mug body", s3d.circle(BODY_D), BODY_H)
s3d.hole(body, BODY_D - 2 * WALL, on=body.face("top"), depth=BODY_H - WALL)
s3d.fillet(body, 3, edges="bottom")
handle_profile = s3d.poly([(21, 49), (HANDLE_OUT - 4, 49), (HANDLE_OUT, 45), (HANDLE_OUT, 12), (HANDLE_OUT - 4.75, 12), (HANDLE_OUT - 4.75, 42), (HANDLE_OUT - 5.75, 44), (21, 44)])
handle = s3d.extrude("handle", handle_profile, HANDLE_DEPTH)
handle = s3d.at(handle, rx=90, y=HANDLE_DEPTH / 2)
s3d.join(body, handle)
