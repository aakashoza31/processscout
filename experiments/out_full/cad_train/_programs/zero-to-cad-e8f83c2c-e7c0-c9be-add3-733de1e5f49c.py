import sand3d as s3d

MAX_DIM = 100.0
HUB_RADIUS = MAX_DIM * 0.15
PLATE_THICK = MAX_DIM * 0.12
OUTER_RADIUS = MAX_DIM * 0.45
SPLINE_COUNT = 8
SPLINE_W = MAX_DIM * 0.025
SPLINE_H = MAX_DIM * 0.06
CHAMFER_D = MAX_DIM * 0.005
CENTRAL_HOLE_R = HUB_RADIUS * 0.3

plate = s3d.loft("Lofted plate",
    s3d.at(s3d.circle(2 * HUB_RADIUS), z=0),
    s3d.at(s3d.circle(2 * (HUB_RADIUS + SPLINE_H)), z=PLATE_THICK / 2),
    s3d.at(s3d.circle(2 * OUTER_RADIUS), z=PLATE_THICK))
s3d.hole(plate, 2 * CENTRAL_HOLE_R)
slot = s3d.extrude("Spline slot", s3d.rect(SPLINE_W, SPLINE_H), PLATE_THICK * 3)
slot = s3d.at(slot, z=-PLATE_THICK)
slots = s3d.at(slot, on=s3d.ring(SPLINE_COUNT, HUB_RADIUS + SPLINE_H / 2))
s3d.cut(plate, slots)
s3d.chamfer(plate, CHAMFER_D, angle=30)