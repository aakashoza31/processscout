import sand3d as s3d

SHAFT_RADIUS = 4.0
SHAFT_DEPTH = 50.0
HEAD_RADIUS = 6.0
HEAD_DEPTH = 8.0
MARK_DEPTH = 0.5
MARK_SIZE = 3.5
MARK_OVERLAP = 0.2

shaft = s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_DEPTH)
head = s3d.at(s3d.cylinder("head", HEAD_RADIUS * 2, HEAD_DEPTH), z=SHAFT_DEPTH)
body = s3d.join(shaft, head)
mark = s3d.extrude("mark", s3d.text("8-50", MARK_SIZE), MARK_DEPTH)
mark = s3d.at(mark, z=SHAFT_DEPTH + HEAD_DEPTH - MARK_OVERLAP)
s3d.join(body, mark)