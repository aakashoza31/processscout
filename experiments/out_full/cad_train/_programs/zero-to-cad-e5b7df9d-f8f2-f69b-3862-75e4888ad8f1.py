import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 6.0
FRAME_SIDE = 50.0
FRAME_THICKNESS = 4.0
FRAME_HEIGHT = 8.0
CHAMFER_DIST = 1.0
COUNTERSINK_DIAMETER = 3.0
COUNTERSINK_DEPTH = 2.0
COUNTERSINK_CSK_DIA = 5.5

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_HEIGHT)
outer = s3d.extrude("frame", s3d.rect(FRAME_SIDE, FRAME_SIDE, chamfer=CHAMFER_DIST), FRAME_HEIGHT)
inner_side = FRAME_SIDE - 2 * FRAME_THICKNESS
opening = s3d.extrude("opening", s3d.rect(inner_side, inner_side, chamfer=CHAMFER_DIST), FRAME_HEIGHT + 0.002)
opening = s3d.at(opening, z=-0.001)
s3d.cut(outer, opening)
outer = s3d.at(outer, z=BASE_HEIGHT)
s3d.join(base, outer)
hole_frames = s3d.ring(4, FRAME_SIDE / 2, start=0, angle=360).turn(rz=45)
s3d.hole(base, COUNTERSINK_DIAMETER, cbore=(COUNTERSINK_CSK_DIA, COUNTERSINK_DEPTH), on=hole_frames)