import sand3d as s3d

OUTER_DIAM = 80.0
INNER_DIAM = 40.0
THICKNESS = 12.0
BLIND_HOLE_DIAM = 20.0
BLIND_HOLE_DEPTH = 8.0
SLOT_WIDTH = 6.0
SLOT_MARGIN = 4.0
COUNTERBORE_DIAM = 12.0
COUNTERBORE_DEPTH = 4.0
CHAMFER_DIST = 1.0

outer_r = OUTER_DIAM / 2
inner_r = INNER_DIAM / 2
slot_length = outer_r - inner_r - 2 * SLOT_MARGIN
slot_center_r = (inner_r + outer_r) / 2
clearance = THICKNESS * 0.1
plate = s3d.cylinder("parametric_part", OUTER_DIAM, THICKNESS)
s3d.hole(plate, BLIND_HOLE_DIAM, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, THICKNESS)))
frames = s3d.ring(4, slot_center_r)
slot_tool = s3d.extrude("through_slot", s3d.rect(SLOT_WIDTH, slot_length), THICKNESS + 2 * clearance)
slot_tool = s3d.at(slot_tool, z=-clearance)
s3d.cut(plate, s3d.at(slot_tool, on=frames))
ends = [frame.move(y=slot_length / 2).move(z=THICKNESS) for frame in frames] + [frame.move(y=-slot_length / 2).move(z=THICKNESS) for frame in frames]
s3d.hole(plate, COUNTERBORE_DIAM, depth=COUNTERBORE_DEPTH, on=ends)
s3d.chamfer(plate, CHAMFER_DIST, edges="top")