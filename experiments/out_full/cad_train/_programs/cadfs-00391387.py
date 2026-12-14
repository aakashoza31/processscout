import sand3d as s3d

WIDTH = 76.2
SIDE_HEIGHT = 63.5
APEX_X = WIDTH / 2
APEX_Y = 114.3
OUTER_OFFSET = 3.175
OUTER_APEX_Y = 119.59
OUTER_SHOULDER_Y = 64.56
DEPTH = 12.7
CHAMFER_FACE_OFFSET = 2.794
CHAMFER_DEPTH = 6.35

outer = [(-OUTER_OFFSET, -OUTER_OFFSET), (WIDTH + OUTER_OFFSET, -OUTER_OFFSET), (WIDTH + OUTER_OFFSET, OUTER_SHOULDER_Y), (APEX_X, OUTER_APEX_Y), (-OUTER_OFFSET, OUTER_SHOULDER_Y)]
inner = [(0, 0), (WIDTH, 0), (WIDTH, SIDE_HEIGHT), (APEX_X, APEX_Y), (0, SIDE_HEIGHT)]

frame = s3d.extrude("frame", s3d.poly(outer), DEPTH)
s3d.chamfer(frame, CHAMFER_FACE_OFFSET, edges="top")
opening = s3d.extrude("opening", s3d.poly(inner), DEPTH)
s3d.cut(frame, opening)
