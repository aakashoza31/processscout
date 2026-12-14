import sand3d as s3d

CAP_OUTER_DIA = 70
CAP_HEIGHT = 30
WALL_THICKNESS = 5
MARGIN = 5
HOLE_DIA = 6
COUNTERBORE_DIA = 10
COUNTERBORE_DEPTH = 4
CHAMFER = 1
SLOT_WIDTH = 8
SLOT_LENGTH = 15
SLOT_DEPTH = WALL_THICKNESS
VENT_HOLE_DIA = 3
VENT_SPACING = 12
VENT_GRID_EXTENT = 30

cap = s3d.extrude("cap", s3d.circle(CAP_OUTER_DIA), CAP_HEIGHT - CHAMFER)
rim = s3d.at(s3d.extrude("rim", s3d.circle(CAP_OUTER_DIA), CHAMFER, taper=45), z=CAP_HEIGHT - CHAMFER)
s3d.join(cap, rim)
cavity = s3d.at(s3d.cylinder("cavity", CAP_OUTER_DIA - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
hole_radius = CAP_OUTER_DIA / 2 - WALL_THICKNESS - MARGIN
mounts = s3d.ring(4, hole_radius)
s3d.hole(cap, HOLE_DIA, on=mounts)
s3d.hole(cap, HOLE_DIA, on=mounts, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH), csk=(COUNTERBORE_DIA + 2 * CHAMFER, 90))
s3d.hole(cap, VENT_HOLE_DIA, on=s3d.grid(6, 6, VENT_SPACING, VENT_SPACING))
slot = s3d.at(s3d.box("side slot", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH), x=CAP_OUTER_DIA / 2, z=0)
s3d.cut(cap, slot)
