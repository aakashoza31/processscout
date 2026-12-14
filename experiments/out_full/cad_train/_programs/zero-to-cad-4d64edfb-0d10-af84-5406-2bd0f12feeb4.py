import sand3d as s3d

MAX_LENGTH = 30.0
BASE_DIA = 30.0
BASE_H = 10.0
HEAD_TOP_DIA = 20.0
HEAD_H = MAX_LENGTH - BASE_H
FILLET_R = 2.0
SET_SCREW_DIA = 4.0
SET_SCREW_HEAD_DIA = 8.0
SET_SCREW_DEPTH = 5.0

body = s3d.revolve("KnobBody", [(0, 0), (BASE_DIA / 2, 0), (BASE_DIA / 2, BASE_H), (HEAD_TOP_DIA / 2, MAX_LENGTH), (0, MAX_LENGTH)])
s3d.fillet(body, FILLET_R, edges="all")
socket = s3d.at(s3d.extrude("SocketCutter", s3d.polygon(6, SET_SCREW_HEAD_DIA), SET_SCREW_DEPTH), x=HEAD_TOP_DIA / 2 - SET_SCREW_DEPTH / 2, y=0, z=BASE_H + HEAD_H / 2, ry=90)
s3d.cut(body, socket)