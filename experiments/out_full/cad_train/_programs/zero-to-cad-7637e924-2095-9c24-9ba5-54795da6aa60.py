import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 8.0
FRAME_THICKNESS = 6.0
FRAME_HEIGHT = 12.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_ANGLE = 30.0
CHAMFER_DISTANCE = 0.5

part = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_HEIGHT + FRAME_HEIGHT)
rim_outer = s3d.cylinder("rim outer", (BASE_RADIUS + FRAME_THICKNESS) * 2, FRAME_HEIGHT)
rim_inner = s3d.cylinder("rim inner", BASE_RADIUS * 2, FRAME_HEIGHT)
rim = s3d.at(s3d.cut(rim_outer, rim_inner), z=BASE_HEIGHT)
s3d.join(part, rim)
hole_frames = (
    s3d.ring(3, BASE_RADIUS + FRAME_THICKNESS * 0.2, start=-HOLE_SPACING_ANGLE, angle=HOLE_SPACING_ANGLE * 2)
    + s3d.ring(3, BASE_RADIUS + FRAME_THICKNESS * 0.5, start=-HOLE_SPACING_ANGLE, angle=HOLE_SPACING_ANGLE * 2)
    + s3d.ring(3, BASE_RADIUS + FRAME_THICKNESS * 0.8, start=-HOLE_SPACING_ANGLE, angle=HOLE_SPACING_ANGLE * 2)
)
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)
