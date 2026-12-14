import sand3d as s3d
MAIN_RADIUS = 3.175
MAIN_DEPTH = 50.8
CAP_RADIUS = 3.81
CAP_DEPTH = 3.39
body = s3d.cylinder("main body", MAIN_RADIUS * 2, MAIN_DEPTH)
cap = s3d.at(s3d.cylinder("raised cap", CAP_RADIUS * 2, CAP_DEPTH), z=MAIN_DEPTH)
s3d.join(body, cap)